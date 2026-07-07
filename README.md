# Weather Forecast Application

A simple Python command-line weather app that lets you search weather by city and view a short 5-day forecast.

## Features
- Search current weather by city
- Display temperature, humidity, and weather conditions
- Show a 5-day forecast
- Handle API and JSON errors gracefully

## Setup
1. Sign up for an API key at OpenWeatherMap.
2. Set your environment variable:
   - Windows PowerShell: `$env:OPENWEATHER_API_KEY="your_key_here"`
   - Command Prompt: `set OPENWEATHER_API_KEY=your_key_here`
3. Run the app:
   - `python weather_app.py "London"`

## Testing
Run the tests with:
- `python -m unittest discover -s tests -v`
