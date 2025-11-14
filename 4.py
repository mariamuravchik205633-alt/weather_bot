from aiogram import Bot, Dispatcher
from config import Config


# Инициализация бота и диспетчера
bot = Bot(token=Config.TG_KEY)
dp = Dispatcher()

from .handlers import register_handlers


# Регистрируем все обработчики
register_handlers(dp)