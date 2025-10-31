import asyncio
from datetime import datetime
import logging
import os
import threading

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv
from flask import Flask
import requests


# Инициализация Flask приложения
app = Flask(__name__)

# Загружаем переменные из .env
load_dotenv()

# Читаем ключи из переменных окружения
API_KEY = os.getenv("API_KEY")
TG_KEY = os.getenv("TG_KEY")

if not API_KEY:
    raise ValueError("Не найден API_KEY в переменных окружения (.env)")
if not TG_KEY:
    raise ValueError("Не найден TG_KEY в переменных окружения (.env)")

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

# Функция для запуска бота в отдельном потоке
def run_bot():
    async def start_bot():
        logging.basicConfig(level=logging.INFO)
        print("🤖 Бот запущен...")
        await dp.start_polling(bot)
    
    asyncio.run(start_bot())

# Flask маршруты
@app.route('/')
def home():
    return {
        "status": "online", 
        "service": "Weather Telegram Bot",
        "message": "Бот работает корректно"
    }

@app.route('/health')
def health_check():
    return {"status": "healthy"}, 200

@app.route('/weather/<city>')
def weather_api(city):
    """API endpoint для получения погоды через веб"""
    weather_data = get_weather(city)
    return {"city": city, "weather": weather_data}

# Основная функция
def main():
    # Запускаем бота в отдельном потоке
    bot_thread = threading.Thread(target=run_bot, daemon=True)
    bot_thread.start()
    
    print("🚀 Запуск Flask приложения...")
    # Получаем порт из переменных окружения (для Render)
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)

if __name__ == "__main__":
    main()