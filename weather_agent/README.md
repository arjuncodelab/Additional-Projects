# Weather and AQI Reporter

A command-line Python script that detects your approximate location from your IP address, then prints the current weather and air quality for that location.

## Features

- Detects your city, region, and country from your IP address
- Shows the current temperature, date, time, and weather condition
- Shows the overall US AQI and the AQI for PM2.5 and PM10, with their categories
- Shows the concentrations of PM2.5, PM10, carbon dioxide, nitrogen dioxide, and sulphur dioxide
- Loads API credentials from a `.env` file, so they stay out of the code
- Handles network errors and unexpected responses without crashing

## Requirements

- Python 3.8 or newer
- The `requests` and `python-dotenv` libraries
- An internet connection
- An API key for the location service, if you use one (see [Setting up credentials](#setting-up-credentials))

## Installation

1. Download `weather_aqi.py` from this repository, or clone the repository:

   ```bash
   git clone https://github.com/arjuncodelab/Python-Project/weather_agent/weather-aqi.git
   cd weather-aqi
   ```

2. Install the required libraries:

   ```bash
   pip install requests python-dotenv
   ```

## Setting up credentials

The script reads secrets from a `.env` file in the same folder as `weather_aqi.py`. Never commit this file to GitHub.

1. Copy the example file:

   ```bash
   cp .env.example .env
   ```

   On Windows, use `copy .env.example .env`.

2. Open `.env` and replace the placeholder with your key:

   ```
   IPAPI_KEY=your_api_key_here
   ```

3. Make sure `.gitignore` contains this line so the file is never uploaded:

   ```
   .env
   ```

## Usage

Run the script from the folder that contains it:

```bash
python weather_aqi.py
```

On some systems you may need to use `python3` instead of `python`.

### Example output

```
Good afternoon
Date: 2026-12-08, Time: 14:00
==============Weather Report==============
City :New Delhi
Region: Delhi, Country: India
Current Temp: 18.5°C
Current Weather: Mainly clear
=================AQI Report=================
Overall AQI: 140 (Unhealthy for Sensitive Groups)
PM 2.5 AQI: 91 (Moderate)
PM 10 AQI: 36 (Good)
PM 2.5: 30.6µg/m³
PM 10: 38.3µg/m³
Carbon dioxide: 452ppm
Nitrogen dioxide: 12.4µg/m³
Sulphur dioxide: 3.1µg/m³
```

The numbers above are illustrative, and your output will differ.

## API usage limits

| Plan | Requests allowed |
|---|---|
| Public free tier (no account) | 10 requests |
| Free account | Up to 30 requests |
| Paid plans | Based on your requirements |

Each run of the script makes multiple requests, so a small quota can be used up quickly. Check the provider's pricing page for current limits.

## How it works

1. The script calls `ipapi.is` to get your approximate latitude, longitude, city, region, and country.
2. It sends those coordinates to the Open-Meteo weather API and prints the current weather.
3. It sends the same coordinates to the Open-Meteo air quality API and prints the AQI values and pollutant concentrations.

## Notes and limitations

- Location is based on your IP address, so it may be inaccurate, especially on mobile networks or VPNs.
- Air quality values come from Open-Meteo's model estimates for a grid cell, not from ground monitoring stations. They can differ from the readings shown by local air quality apps or government monitors.
- AQI values use the US EPA scale. Some countries, including India, use a different AQI scale.
- Carbon dioxide is shown as a concentration only, because there is no standard AQI for it.

## Troubleshooting

- **`ModuleNotFoundError: No module named 'requests'`**: run `pip install requests python-dotenv`.
- **"Could not get your location"**: check your internet connection and your `IPAPI_KEY` in `.env`, or try again later if the service is unavailable.
- **"unexpected response"**: the API format may have changed. Check the provider's documentation for the current field names.

## Data sources

- IP geolocation: [ipapi.is](https://ipapi.is)
- Weather and air quality: [Open-Meteo](https://open-meteo.com)

## License

This project is licensed under the Apache License 2.0. See the [LICENSE](./LICENSE) file for details.
