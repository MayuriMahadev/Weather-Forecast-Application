import os
from flask import Flask, render_template_string, request

import weather_app


app = Flask(__name__)


HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Weather Forecast</title>
    <style>
      body { font-family: Arial, sans-serif; margin: 2rem; background: #f5f7fb; color: #1f2937; }
      .card { background: white; padding: 1.5rem; border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.08); max-width: 700px; }
      input, button { padding: 0.6rem; font-size: 1rem; margin-top: 0.5rem; }
      button { background: #2563eb; color: white; border: none; border-radius: 6px; cursor: pointer; }
      pre { white-space: pre-wrap; background: #eef2ff; padding: 1rem; border-radius: 8px; }
    </style>
  </head>
  <body>
    <div class="card">
      <h1>Weather Forecast</h1>
      <form method="get">
        <label for="city">Enter a city:</label><br>
        <input id="city" name="city" value="{{ city or '' }}" placeholder="e.g. Pune" />
        <button type="submit">Get Weather</button>
      </form>

      {% if error %}
        <p style="color: red;">{{ error }}</p>
      {% endif %}

      {% if current_weather %}
        <pre>{{ current_weather }}</pre>
      {% endif %}

      {% if forecast %}
        <pre>{{ forecast }}</pre>
      {% endif %}
    </div>
  </body>
</html>
"""


def create_app():
    @app.route("/", methods=["GET"])
    def home():
        city = request.args.get("city", "").strip()

        if not city:
            return render_template_string(HTML_TEMPLATE, city="", current_weather="", forecast="", error="")

        try:
            api_key = weather_app.get_api_key()
            current_weather = weather_app.fetch_weather_data(city, api_key)
            forecast_data = weather_app.fetch_forecast_data(city, api_key)
            return render_template_string(
                HTML_TEMPLATE,
                city=city,
                current_weather=weather_app.format_current_weather(current_weather),
                forecast=weather_app.format_forecast(forecast_data),
                error="",
            )
        except weather_app.WeatherAPIError as exc:
            return render_template_string(
                HTML_TEMPLATE,
                city=city,
                current_weather="",
                forecast="",
                error=str(exc),
            )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
