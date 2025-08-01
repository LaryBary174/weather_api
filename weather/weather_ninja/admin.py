from django.contrib import admin
from .models import ForecastCityWeather

@admin.register(ForecastCityWeather)
class ForecastCityWeatherAdmin(admin.ModelAdmin):
    pass
