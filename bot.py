import os

from dotenv import load_dotenv


load_dotenv()

class Config:
    """Конфигурация приложения"""
    API_KEY = os.getenv("API_KEY")
    TG_KEY = os.getenv("TG_KEY")
    WEBHOOK_HOST = os.getenv("RENDER_EXTERNAL_URL")
    WEBHOOK_PATH = "/webhook"
    PORT = int(os.environ.get("PORT", 443))
    
    # Валидация конфигурации
    @classmethod
    def validate(cls):
        if not cls.API_KEY:
            raise ValueError("Не найден API_KEY в переменных окружения")
        if not cls.TG_KEY:
            raise ValueError("Не найден TG_KEY в переменных окружения")
        
        if not cls.WEBHOOK_HOST:
            cls.WEBHOOK_HOST = os.getenv("WEBHOOK_URL") or f"https://{os.getenv('RENDER_SERVICE_NAME')}.onrender.com"
        
        print(f"🔧 Конфигурация: PORT={cls.PORT}, WEBHOOK_HOST={cls.WEBHOOK_HOST}")
        
from datetime import datetime

from config import Config
import requests


class WeatherService:
    """Сервис для работы с погодными данными"""
    
    @staticmethod
    def get_weather(city="Saint Petersburg"):
        """Получение данных о погоде"""
        params = {
            "q": city,
            "appid": Config.API_KEY,
            "units": "metric",
            "lang": "ru",
        }
        
        try:
            response = requests.get("https://api.openweathermap.org/data/2.5/weather", params=params)
            response.raise_for_status()
            data = response.json()
            
            return WeatherService._format_weather_data(data, city)
            
        except requests.exceptions.RequestException as e:
            return f"❌ Ошибка при получении данных: {e}"
        except KeyError:
            return "❌ Город не найден или ошибка в данных API"
    
    @staticmethod
    def _format_weather_data(data, city):
        """Форматирование данных о погоде"""
        weather_info = (
            f"🌤 Погода в {city}:\n"
            f"🗒 <b>Состояние:</b> {data['weather'][0]['description'].capitalize()}\n"
            f"🌡 <b>Температура:</b> {data['main']['temp']} °C\n"
            f"• <b>Ощущается как:</b> {data['main']['feels_like']} °C\n"
            f"💧 <b>Влажность:</b> {data['main']['humidity']}%\n"
            f"📊 <b>Давление:</b> {data['main'].get('grnd_level', data['main']['pressure'])} гПа\n"
            f"💨 <b>Скорость ветра:</b> {data['wind']['speed']} м/с"
        )
        
        # Добавляем время заката, если есть
        if 'sunset' in data['sys']:
            sunset_timestamp = data["sys"]["sunset"]
            sunset_time = datetime.fromtimestamp(sunset_timestamp).strftime('%H:%M:%S')
            weather_info += f"\n• Закат: {sunset_time}"
            
        return weather_info        
        
from aiogram import F
from aiogram.filters import Command
from aiogram.types import Message

from .weather_service import WeatherService


class MessageHandlers:
    """Обработчики сообщений бота"""
    
    @staticmethod
    async def cmd_start(message: Message):
        """Обработчик команды /start"""
        await message.answer(
            "👋 Привет! Я бот погоды.\n"
            "Отправь мне название города или используй команду:\n"
            "/weather <город> - для получения погоды\n"
            "/weather - погода в Санкт-Петербурге"
        )
    
    @staticmethod
    async def cmd_weather(message: Message):
        """Обработчик команды /weather"""
        city = message.text.split(maxsplit=1)
        
        if len(city) > 1:
            city_name = city[1]
        else:
            city_name = "Saint Petersburg"
        
        weather_text = WeatherService.get_weather(city_name)
        await message.answer(weather_text)
    
    @staticmethod
    async def handle_city_name(message: Message):
        """Обработчик текстовых сообщений (название города)"""
        city_name = message.text.strip()
        
        if not city_name.startswith('/'):
            weather_text = WeatherService.get_weather(city_name)
            await message.answer(weather_text)
    
    @staticmethod
    async def unknown_command(message: Message):
        """Обработчик неизвестных команд"""
        await message.answer("🤔 Не понимаю команду. Используйте /start для справки")

def register_handlers(dp):
    """Регистрация всех обработчиков"""
    dp.message.register(MessageHandlers.cmd_start, Command("start"))
    dp.message.register(MessageHandlers.cmd_weather, Command("weather"))
    dp.message.register(
        MessageHandlers.handle_city_name, 
        F.text & ~F.text.startswith('/')
    )
    dp.message.register(MessageHandlers.unknown_command)        
        
from aiogram import Bot, Dispatcher


# Инициализация бота и диспетчера
bot = Bot(token=Config.TG_KEY)
dp = Dispatcher()

from .handlers import register_handlers


# Регистрируем все обработчики
register_handlers(dp)        
        
import logging

from aiogram.webhook.aiohttp_server import SimpleRequestHandler
from aiohttp import web
from bot import bot, dp
from bot.weather_service import WeatherService
from config import Config


class WebServer:
    """Веб-сервер для обработки вебхуков"""
    
    def __init__(self):
        self.app = web.Application()
        self.runner = None
    
    async def setup_webhook(self, app):
        """Настройка вебхука при запуске"""
        if Config.WEBHOOK_HOST:
            webhook_url = f"{Config.WEBHOOK_HOST}{Config.WEBHOOK_PATH}"
            await bot.set_webhook(webhook_url)
            logging.info(f"✅ Webhook установлен: {webhook_url}")
            print(f"✅ Webhook установлен: {webhook_url}")
        else:
            logging.warning("❌ WEBHOOK_HOST не установлен, вебхук не настроен")
    
    async def shutdown_webhook(self, app):
        """Удаление вебхука при завершении"""
        await bot.delete_webhook()
        logging.info("✅ Webhook удален")
        print("✅ Webhook удален")
    
    def setup_routes(self):
        """Настройка маршрутов"""
        # Вебхук для Telegram
        webhook_requests_handler = SimpleRequestHandler(
            dispatcher=dp,
            bot=bot,
        )
        webhook_requests_handler.register(self.app, path=Config.WEBHOOK_PATH)
        
        # Дополнительные маршруты
        self.app.router.add_get('/', self.home)
        self.app.router.add_get('/health', self.health_check)
        self.app.router.add_get('/weather/{city}', self.weather_api)
        self.app.router.add_get('/bot/info', self.bot_info)
    
    async def home(self, request):
        """Главная страница"""
        return web.json_response({
            "status": "online", 
            "service": "Weather Telegram Bot",
            "mode": "webhook + polling",
            "webhook_host": Config.WEBHOOK_HOST,
            "port": Config.PORT,
            "message": "Бот работает в режиме вебхука и поллинга"
        })
    
    async def health_check(self, request):
        """Проверка здоровья"""
        return web.json_response({"status": "healthy"})
    
    async def weather_api(self, request):
        """API для получения погоды"""
        city = request.match_info.get('city', 'Saint Petersburg')
        weather_data = WeatherService.get_weather(city)
        return web.json_response({"city": city, "weather": weather_data})
    
    async def bot_info(self, request):
        """Информация о состоянии бота"""
        me = await bot.get_me()
        webhook_info = await bot.get_webhook_info()
        return web.json_response({
            "bot_username": me.username,
            "bot_first_name": me.first_name,
            "webhook_url": webhook_info.url,
            "webhook_pending_updates": webhook_info.pending_update_count,
            "mode": "webhook + polling"
        })
    
    async def start(self):
        """Запуск веб-сервера"""
        self.setup_routes()
        
        # Настройка обработчиков запуска и завершения
        self.app.on_startup.append(self.setup_webhook)
        self.app.on_shutdown.append(self.shutdown_webhook)
        
        # Запуск сервера
        self.runner = web.AppRunner(self.app)
        await self.runner.setup()
        site = web.TCPSite(self.runner, host='0.0.0.0', port=Config.PORT)
        await site.start()
        
        print(f"✅ Веб-сервер запущен на порту {Config.PORT}")
        return self.runner
    
    async def stop(self):
        """Остановка веб-сервера"""
        if self.runner:
            await self.runner.cleanup()        
        
import asyncio

from bot import dp
from config import Config
from web.server import WebServer


async def start_polling():
    """Запуск поллинга"""
    try:
        print("🔄 Запуск поллинга...")
        await dp.start_polling(bot)
    except Exception as e:
        print(f"❌ Ошибка в поллинге: {e}")
    finally:
        await bot.session.close()

async def main():
    """Основная функция запуска"""
    # Валидация конфигурации
    Config.validate()
    
    # Настройка логирования
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    try:
        # Запускаем веб-сервер и поллинг одновременно
        print("🚀 Запуск бота в режиме вебхука и поллинга...")
        
        # Запускаем веб-сервер
        web_server = WebServer()
        runner = await web_server.start()
        
        # Запускаем поллинг в фоне
        polling_task = asyncio.create_task(start_polling())
        
        # Ждем завершения
        await polling_task
        
    except KeyboardInterrupt:
        print("🛑 Получен сигнал прерывания...")
    except Exception as e:
        print(f"❌ Критическая ошибка: {e}")
    finally:
        # Корректное завершение
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())        

