from ninja import NinjaAPI, Path
from .schemas import WeatherGet, ErrorOut, ForecastIn, ForecastCreatePayload, ForecastGetResponse
from .services import fetch_weather, fetch_lat_lon, fetch_weather_forecast
from .models import ForecastCityWeather
from datetime import datetime

api = NinjaAPI()


@api.get("/weather/{city}", response={
    200: WeatherGet,
    400: ErrorOut
})
def weather(request, city: str):
    try:
        lat, lon = fetch_lat_lon(city)
    except ValueError as e:
        return 400, {"error": str(e)}
    data = fetch_weather(lat, lon)
    response_data = {
        "city": data["name"],
        "temperature": data["main"]["temp"]
    }

    return 200, response_data


@api.get("/forecast/{city}/{date}", response={200: ForecastGetResponse, 400: ErrorOut})
def get_forecast(request, params: Path[ForecastIn]):
    try:
        data_obj = datetime.strptime(params.date, '%d.%m.%Y').date()
        city_from_db = ForecastCityWeather.objects.get(city=params.city, date=data_obj)
        return 200, {"city": city_from_db.city, "temperature": city_from_db.temp, 'date': params.date}
    except ForecastCityWeather.DoesNotExist:
        pass
    try:
        lat, lon = fetch_lat_lon(params.city)
        forecast_data = fetch_weather_forecast(lat, lon, params.date)
        return 200, {
            "city": params.city,
            "temperature": forecast_data["main"]["temp"],
            "date": params.date
        }
    except ValueError as e:
        return 400, {"error": str(e)}


@api.post("/forecast/create", response={201: ForecastGetResponse, 400: ErrorOut})
def post_forecast(request, payload: ForecastCreatePayload):
    try:
        data_obj = datetime.strptime(payload.date, '%d.%m.%Y').date()
        forecast, created = ForecastCityWeather.objects.update_or_create(
            city=payload.city,
            date=data_obj,
            defaults={'temp': payload.temp}

        )
        return 201, {
            "city": forecast.city,
            'date': forecast.date.strftime('%d.%m.%Y'),
            "temperature": forecast.temp
        }
    except ValueError as e:
        return 400, {"error": str(e)}
