
import requests

from django.core.cache import cache


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_coordinates(profile):

    # First preference: GPS coordinates
    if profile.latitude is not None and profile.longitude is not None:
        return float(profile.latitude), float(profile.longitude)

    # Otherwise use manually entered city and country
    if not profile.city or not profile.country:
        return None

    response = requests.get(
        GEOCODING_URL,
        params={
            "name": f"{profile.city}, {profile.country}",
            "count": 1,
            "language": "en",
            "format": "json",
        },
        timeout=10
    )

    response.raise_for_status()

    results = response.json().get("results", [])

    if not results:
        return None

    location = results[0]

    return location["latitude"], location["longitude"]


def get_weather_for_profile(profile):

    coordinates = get_coordinates(profile)

    if not coordinates:
        return {
            "available": False,
            "message": "Please provide your city and country or enable location."
        }

    latitude, longitude = coordinates

    cache_key = (
        f"glowguide_weather_"
        f"{latitude:.2f}_{longitude:.2f}"
    )

    cached_weather = cache.get(cache_key)

    if cached_weather:
        return cached_weather

    response = requests.get(
        WEATHER_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "precipitation,"
                "weather_code,"
                "uv_index"
            ),
            "daily": "uv_index_max",
            "timezone": "auto",
            "forecast_days": 1,
        },
        timeout=10
    )

    response.raise_for_status()

    data = response.json()
    current = data.get("current", {})

    if not current:
        return {
            "available": False,
            "message": "Weather information is currently unavailable."
        }

    weather = {
        "available": True,
        "temperature": current.get("temperature_2m"),
        "feels_like": current.get("apparent_temperature"),
        "humidity": current.get("relative_humidity_2m"),
        "precipitation": current.get("precipitation"),
        "uv_index": current.get("uv_index"),
        "daily_uv_max": (
            data.get("daily", {})
            .get("uv_index_max", [None])[0]
        ),
        "weather_code": current.get("weather_code"),
        "unit_temperature": data.get(
            "current_units", {}
        ).get("temperature_2m", "°C"),
        "unit_humidity": data.get(
            "current_units", {}
        ).get("relative_humidity_2m", "%"),
    }

    cache.set(cache_key, weather, 1800)

    return weather
