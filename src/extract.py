import requests

URL = "https://api.open-meteo.com/v1/forecast?latitude=-22.90&longitude=-43.20&hourly=temperature_2m,precipitation,windspeed_10m&timezone=auto&past_days=7"

def get_weather_data():
    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print(f"Erro ao consumir API: {e}")
        return None