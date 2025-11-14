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