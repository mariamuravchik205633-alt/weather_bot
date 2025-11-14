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