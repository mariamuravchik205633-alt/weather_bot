import asyncio
from datetime import datetime
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.webhook.aiohttp_server import SimpleRequestHandler
from aiohttp import web
from dotenv import load_dotenv
import requests


# Загружаем переменные из .env
load_dotenv()

# Читаем ключи из переменных окружения
API_KEY = os.getenv("API_KEY")
TG_KEY = os.getenv("TG_KEY")
WEBHOOK_HOST = os.getenv("RENDER_EXTERNAL_URL")  # Render автоматически устанавливает эту переменную
WEBHOOK_PATH = "/webhook"

if not API_KEY:
    raise ValueError("Не найден API_KEY в переменных окружения (.env)")
if not TG_KEY:
    raise ValueError("Не найден TG_KEY в переменных окружения (.env)")

# Если WEBHOOK_HOST не установлен, попробуем получить из других переменных Render
if not WEBHOOK_HOST:
    WEBHOOK_HOST = os.getenv("WEBHOOK_URL") or f"https://{os.getenv('RENDER_SERVICE_NAME')}.onrender.com"

print(f"🔧 Конфигурация: PORT={os.getenv('PORT')}, WEBHOOK_HOST={WEBHOOK_HOST}")

# Инициализация бота и диспетчера
bot = Bot(token=TG_KEY)
dp = Dispatcher()

# Функция для получения погоды
def get_weather(city="Saint Petersburg"):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ru",
    }
    
    try:
        r = requests.get("https://api.openweathermap.org/data/2.5/weather", params=params)
        r.raise_for_status()
        data = r.json()
        
        # Формируем ответ
        weather_info = (
            f"🌤 Погода в {city}:\n"
            f"• Состояние: {data['weather'][0]['description'].capitalize()}\n"
            f"• Температура: {data['main']['temp']} °C\n"
            f"• Ощущается как: {data['main']['feels_like']} °C\n"
            f"• Влажность: {data['main']['humidity']}%\n"
            f"• Давление: {data['main'].get('grnd_level', data['main']['pressure'])} гПа\n"
            f"• Скорость ветра: {data['wind']['speed']} м/с"
        )
        
        # Добавляем время заката, если есть
        if 'sunset' in data['sys']:
            sunset_timestamp = data["sys"]["sunset"]
            sunset_time = datetime.fromtimestamp(sunset_timestamp).strftime('%H:%M:%S')
            weather_info += f"\n• Закат: {sunset_time}"
            
        return weather_info
        
    except requests.exceptions.RequestException as e:
        return f"❌ Ошибка при получении данных: {e}"
    except KeyError:
        return "❌ Город не найден или ошибка в данных API"

# Обработчик команды /start
@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "👋 Привет! Я бот погоды.\n"
        "Отправь мне название города или используй команду:\n"
        "/weather <город> - для получения погоды\n"
        "/weather - погода в Санкт-Петербурге"
    )

# Обработчик команды /weather
@dp.message(Command("weather"))
async def cmd_weather(message: Message):
    # Получаем аргументы команды (название города)
    city = message.text.split(maxsplit=1)
    
    if len(city) > 1:
        city_name = city[1]
    else:
        city_name = "Saint Petersburg"
    
    # Получаем погоду
    weather_text = get_weather(city_name)
    await message.answer(weather_text)

# Обработчик текстовых сообщений (просто название города)
@dp.message(F.text & ~F.text.startswith('/'))
async def handle_city_name(message: Message):
    city_name = message.text.strip()
    
    # Проверяем, что это не команда
    if not city_name.startswith('/'):
        weather_text = get_weather(city_name)
        await message.answer(weather_text)

# Обработчик неизвестных команд
@dp.message()
async def unknown_command(message: Message):
    await message.answer("🤔 Не понимаю команду. Используйте /start для справки")

async def start_polling():
    """Запуск поллинга"""
    try:
        print("🔄 Запуск поллинга...")
        await dp.start_polling(bot)
    except Exception as e:
        print(f"❌ Ошибка в поллинге: {e}")
    finally:
        await bot.session.close()

async def start_web_server():
    """Запуск веб-сервера"""
    # Создаем aiohttp приложение
    app = web.Application()
    
    # Регистрируем обработчик вебхуков
    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
    )
    
    # Регистрируем обработчик для вебхука
    webhook_requests_handler.register(app, path=WEBHOOK_PATH)
    
    # Настраиваем запуск и завершение
    app.on_startup.append(on_startup)
    app.on_shutdown.append(on_shutdown)
    
    # Добавляем обычные маршруты для проверки работы
    async def home(request):
        return web.json_response({
            "status": "online", 
            "service": "Weather Telegram Bot",
            "mode": "webhook + polling",
            "webhook_host": WEBHOOK_HOST,
            "port": os.getenv('PORT'),
            "message": "Бот работает в режиме вебхука и поллинга"
        })
    
    async def health_check(request):
        return web.json_response({"status": "healthy"})
    
    async def weather_api(request):
        city = request.match_info.get('city', 'Saint Petersburg')
        weather_data = get_weather(city)
        return web.json_response({"city": city, "weather": weather_data})
    
    async def bot_info(request):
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
    
    # Регистрируем дополнительные маршруты
    app.router.add_get('/', home)
    app.router.add_get('/health', health_check)
    app.router.add_get('/weather/{city}', weather_api)
    app.router.add_get('/bot/info', bot_info)
    
    # Запускаем приложение на правильном порту
    port = int(os.environ.get("PORT", 443))
    print(f"🌐 Запуск веб-сервера на порту {port}...")
    
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, host='0.0.0.0', port=port)
    await site.start()
    
    print(f"✅ Веб-сервер запущен на порту {port}")
    return runner

async def on_startup(app):
    """Действия при запуске приложения"""
    # Устанавливаем вебхук при запуске
    if WEBHOOK_HOST:
        webhook_url = f"{WEBHOOK_HOST}{WEBHOOK_PATH}"
        await bot.set_webhook(webhook_url)
        logging.info(f"✅ Webhook установлен: {webhook_url}")
        print(f"✅ Webhook установлен: {webhook_url}")
    else:
        logging.warning("❌ WEBHOOK_HOST не установлен, вебхук не настроен")
    
    print("🚀 Бот запущен в режиме: Вебхук + Поллинг")

async def on_shutdown(app):
    """Действия при завершении работы"""
    print("🛑 Завершение работы...")
    
    # Удаляем вебхук при завершении
    await bot.delete_webhook()
    logging.info("✅ Webhook удален")
    print("✅ Webhook удален")
    
    # Останавливаем поллинг
    await dp.storage.close()
    await dp.storage.wait_closed()
    await bot.session.close()

async def main():
    """Основная функция запуска"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    try:
        # Запускаем веб-сервер и поллинг одновременно
        print("🚀 Запуск бота в режиме вебхука и поллинга...")
        
        # Запускаем веб-сервер
        runner = await start_web_server()
        
        # Запускаем поллинг в фоне
        polling_task = asyncio.create_task(start_polling())
        
        # Ждем завершения (никогда не завершится в нормальных условиях)
        await polling_task
        
    except KeyboardInterrupt:
        print("🛑 Получен сигнал прерывания...")
    except Exception as e:
        print(f"❌ Критическая ошибка: {e}")
    finally:
        # Корректное завершение
        await on_shutdown(None)

if __name__ == "__main__":
    # Запускаем основную асинхронную функцию
    asyncio.run(main())