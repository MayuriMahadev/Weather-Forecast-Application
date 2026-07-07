import argparse
import json
import os
import urllib.error
import urllib.parse
import urllib.request


class WeatherAPIError(Exception):
    """Raised when the weather API request fails."""


def fetch_weather_data(city, api_key, units="metric"):
    endpoint = "https://api.openweathermap.org/data/2.5/weather"
    params = urllib.parse.urlencode({
        "q": city,
        "appid": api_key,
        "units": units,
    })
    url = f"{endpoint}?{params}"
    return _request_json(url)


def fetch_forecast_data(city, api_key, units="metric"):
    endpoint = "https://api.openweathermap.org/data/2.5/forecast"
    params = urllib.parse.urlencode({
        "q": city,
        "appid": api_key,
        "units": units,
    })
    url = f"{endpoint}?{params}"
    return _request_json(url)


def _request_json(url):
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            body = response.read().decode("utf-8")

    except urllib.error.HTTPError as exc:
        details = exc.read().decode("utf-8", "ignore")
        raise WeatherAPIError(
            f"Weather API request failed:\n{details}"
        ) from exc

    except urllib.error.URLError as exc:
        raise WeatherAPIError(
            f"Unable to reach the weather service: {exc}"
        ) from exc

    try:
        return json.loads(body)

    except json.JSONDecodeError as exc:
        raise WeatherAPIError(
            "Received invalid JSON from weather service"
        ) from exc


def get_api_key():
    api_key = os.environ.get("OPENWEATHER_API_KEY", "").strip()
    if api_key:
        return api_key

    return "3a2092f5b07c72ab0ea12511b5e5c2d8"


def format_current_weather(data):
    if not data:
        return "No weather data available."

    city_name = data.get("name", "Unknown city")
    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]

    temperature = main.get("temp", "N/A")
    humidity = main.get("humidity", "N/A")
    conditions = weather.get("description", "Unknown")

    return (
        f"\nCurrent Weather in {city_name}\n"
        f"Temperature : {temperature}°C\n"
        f"Humidity    : {humidity}%\n"
        f"Conditions  : {conditions}"
    )


def format_forecast(data):
    if not data:
        return "No forecast data available."

    forecasts = data.get("list", [])

    if not forecasts:
        return "No forecast data available."

    unique_days = []
    seen_dates = set()

    for item in forecasts:
        date = item.get("dt_txt", "").split(" ")[0]

        if date and date not in seen_dates:
            unique_days.append(item)
            seen_dates.add(date)

        if len(unique_days) >= 5:
            break

    lines = ["\n5-Day Forecast:"]

    for item in unique_days:
        date = item.get("dt_txt", "").split(" ")[0]
        main = item.get("main", {})
        weather = item.get("weather", [{}])[0]

        temp = main.get("temp", "N/A")
        humidity = main.get("humidity", "N/A")
        conditions = weather.get("description", "Unknown")

        lines.append(
            f"{date} -> {temp}°C | "
            f"Humidity: {humidity}% | "
            f"{conditions}"
        )

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Weather Forecast Application"
    )

    parser.add_argument(
        "city",
        nargs="?",
        help="City name"
    )

    args = parser.parse_args()

    city = args.city or input("Enter city name: ").strip()

    if not city:
        print("Please provide a city name.")
        return 1

    try:
        api_key = get_api_key()

        current_weather = fetch_weather_data(city, api_key)
        print(format_current_weather(current_weather))

        forecast_data = fetch_forecast_data(city, api_key)
        print(format_forecast(forecast_data))

    except WeatherAPIError as exc:
        print(f"\nError: {exc}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())