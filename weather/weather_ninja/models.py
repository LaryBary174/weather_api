from django.db import models


class ForecastCityWeather(models.Model):
    city = models.CharField(max_length=255)
    temp = models.FloatField()
    date = models.DateField()

    def __str__(self):
        return self.city
