
# pip install requests pandas


import requests
import pandas as pd

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL  = "https://api.open-meteo.com/v1/forecast"


def get_coordinates(city: str) -> dict:
    """
    cauta coord unui oras cu open meteo

    return:
        dict cu cheile: name, country, lat, lon

    raises:
        ValueError: daca orasul nu a fost gasit
        ConnectionError: daca http esueaza
    """
    try:
        response = requests.get(
            GEOCODING_URL,
            params={"name": city, "count": 1, "language": "ro"},
            timeout=10,
        )
        response.raise_for_status()
    except requests.exceptions.RequestException as exc:
        raise ConnectionError(
            f"Nu s-a putut conecta la serviciul de geocodare: {exc}"
        ) from exc

    data = response.json()
    results = data.get("results")

    if not results:
        raise ValueError(f"Orasul '{city}' nu a fost gasit.")

    loc = results[0]
    return {
        "name":    loc.get("name", city),
        "country": loc.get("country", ""),
        "lat":     loc["latitude"],
        "lon":     loc["longitude"],
    }


def get_weather(lat: float, lon: float, days: int = 7) -> dict:
    """
    preia vremea si prognoza pt coord date

    return:
        dict cu:
            "current"  → dict cu valorile meteo curente
            "daily"    → pd.DataFrame cu prognoza zilnica

    raises:
        ConnectionError: dacă http esueaza
    """
    params = {
        "latitude":      lat,
        "longitude":     lon,
        "current":       ",".join([
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m",
            "weather_code",
        ]),
        "daily":         ",".join([
            "temperature_2m_max",
            "temperature_2m_min",
            "precipitation_probability_max",
            "uv_index_max",
        ]),
        "forecast_days": days,
        "timezone":      "auto", #detecteaza automat fusul orar
    }

    try:
        response = requests.get(FORECAST_URL, params=params, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as exc:
        raise ConnectionError(
            f"Nu s-a putut obține prognoza meteo: {exc}"
        ) from exc

    data = response.json()

    current_raw = data["current"]
    current = {
        "temperature":    current_raw["temperature_2m"],
        "humidity":       current_raw["relative_humidity_2m"],
        "feels_like":     current_raw["apparent_temperature"],
        "wind_speed":     current_raw["wind_speed_10m"],
        "weather_code":   current_raw["weather_code"],
    }

    daily_raw = data["daily"]
    daily = pd.DataFrame({
        "time":             daily_raw["time"],
        "temp_max":         daily_raw["temperature_2m_max"],
        "temp_min":         daily_raw["temperature_2m_min"],
        "rain_probability": daily_raw["precipitation_probability_max"],
        "uv_index":         daily_raw["uv_index_max"],
    })

    return {"current": current, "daily": daily}


def describe_weather(code: int) -> str:
    """
    traduce un cod wmo (world meteorological organization) in descriere de vreme
    https://open-meteo.com/en/docs#weathervariables
    """
    descriptions = {
        0:  "☀️ Cer senin",
        1:  "🌤️ Predominant senin",
        2:  "⛅ Parțial noros",
        3:  "☁️ Acoperit",
        45: "🌫️ Ceață",
        48: "🌫️ Ceață cu chiciură",
        51: "🌦️ Burniță ușoară",
        53: "🌦️ Burniță moderată",
        55: "🌧️ Burniță densă",
        56: "🌨️ Burniță înghețată ușoară",
        57: "🌨️ Burniță înghețată intensă",
        61: "🌧️ Ploaie ușoară",
        63: "🌧️ Ploaie moderată",
        65: "🌧️ Ploaie puternică",
        66: "🌨️ Ploaie înghețată ușoară",
        67: "🌨️ Ploaie înghețată puternică",
        71: "❄️ Ninsoare ușoară",
        73: "❄️ Ninsoare moderată",
        75: "❄️ Ninsoare puternică",
        77: "🌨️ Fulgi de gheață",
        80: "🌦️ Averse ușoare",
        81: "🌧️ Averse moderate",
        82: "⛈️ Averse violente",
        85: "🌨️ Averse de ninsoare ușoare",
        86: "❄️ Averse de ninsoare puternice",
        95: "⛈️ Furtună",
        96: "⛈️ Furtună cu grindină mică",
        99: "⛈️ Furtună cu grindină mare",
    }
    return descriptions.get(code, f"🌡️ Cod meteo: {code}")
