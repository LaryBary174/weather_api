from pydantic import field_validator
from ninja import Schema
from datetime import datetime

class WeatherGet(Schema):
    city: str
    temperature: float

class ErrorOut(Schema):
    error: str

class ForecastIn(Schema):
    city: str
    date: str

    @field_validator('date')
    def date_must_be_valid(cls, v):
        try:
            datetime.strptime(v, '%d.%m.%Y')
        except ValueError:
            raise ValueError("Не корректная дата. Должен быть формат ДД.ММ.ГГГГ")
        return v


class ForecastCreatePayload(Schema):
    city: str
    date: str
    temp: float

    @field_validator('date')
    def date_must_be_valid(cls, v):
        try:
            datetime.strptime(v, '%d.%m.%Y')
        except ValueError:
            raise ValueError("Не корректная дата. Должен быть формат ДД.ММ.ГГГГ")
        return v

class ForecastGetResponse(Schema):
    city: str
    date: str
    temperature: float

