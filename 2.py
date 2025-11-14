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