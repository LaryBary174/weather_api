import requests
from datetime import datetime, date, timedelta

from django.conf import settings

api_key = settings.WEATHER_API_KEY


def get_date_from_timestamp(date):
    norm_date = datetime.fromtimestamp(int(date)).date()
    return norm_date.strftime('%d.%m.%Y')


def fetch_lat_lon(city: str):
    url = 'http://api.openweathermap.org/geo/1.0/direct?'
    params = {
        'q': city,
        'appid': api_key
    }
    response = requests.get(url=url, params=params)
    response.raise_for_status()
    data = response.json()
    if not data:
        raise ValueError(f"Город '{city}' не найден")
    return data[0]['lat'], data[0]['lon']


def fetch_weather(lat: float, lon: float):
    url = 'https://api.openweathermap.org/data/2.5/weather'
    params2 = {
        'lat': lat,
        'lon': lon,
        'appid': api_key,
        'units': 'metric'
    }
    response = requests.get(url=url, params=params2)
    response.raise_for_status()
    return response.json()


def fetch_weather_forecast(lat: float, lon: float, target_date: str):
    url = 'https://api.openweathermap.org/data/2.5/forecast'
    today = date.today()
    target_date_obj = datetime.strptime(target_date, '%d.%m.%Y').date()
    if today > target_date_obj:
        raise ValueError('Дата должна быть больше сегодняшнего дня')
    elif target_date_obj > today + timedelta(days=4):
        raise ValueError('Прогноз доступен только на 5 дней вперед')

    params = {
        'lat': lat,
        'lon': lon,
        'appid': api_key,
        'units': 'metric',

    }
    response = requests.get(url=url, params=params)
    response.raise_for_status()
    forecast_data = response.json()['list']
    for day in forecast_data:
        forecast_date = get_date_from_timestamp(day['dt'])
        if forecast_date == target_date:
            return day
    raise ValueError('Прогноз на эту дату не найден')
