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