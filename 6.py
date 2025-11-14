import asyncio
import logging

from bot import bot, dp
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