"""Show the local weather and air quality report for the current IP location."""
import requests
# if using .env file, uncomment the following lines
# import os 
# from dotenv import load_dotenv

# load_dotenv()
# API_KEY = os.getenv("IPAPI_KEY")

def weather_code_explain(code):
    """Return a text description of an Open-Meteo WMO weather code.
    Args:
        code (int): The weather code from the Open-Meteo API.
    Returns:
        str: The description, or "Unknown" if the code isn't recognised.
    """
    weather_code = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        56: "Light freezing drizzle",
        57: "Dense freezing drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        66: "Light freezing rain",
        67: "Heavy freezing rain",
        71: "Slight snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        77: "Snow grains",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        85: "Slight snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm",
        96: "Thunderstorm with slight hail",
        99: "Thunderstorm with heavy hail",
    }
    return weather_code.get(code, "Unknown")



def greetings(local_hour):
    """Return a greeting for the given hour of the day.
    Args:
        local_hour (int): Hour of the day, from 0 to 23.
    Returns:
        str: "Good Morning", "Good Afternoon", "Good Evening", or "Good Night".
    """
    if 5 <= local_hour < 12:
        return "Good Morning"
    elif 12 <= local_hour < 18:
        return "Good Afternoon"
    elif 18 <= local_hour < 20:
      return "Good Evening "
    else:
        return "Good Night"



def get_location():
    """Look up the approximate location of the current IP address.
    Returns:
        dict: A dictionary with 'lat', 'lon', 'city', 'region', and
        'country', or None if the lookup failed.
    """
    ip_url = 'https://ipapi.is/json'
    try:
        response = requests.get(ip_url, timeout= 10)
        data = response.json()
        data_dict = {}
        data_dict['lat'] = data['lat']
        data_dict['lon'] = data['lon']
        data_dict['city'] = data['city']
        data_dict['region'] = data['region']
        data_dict['country'] = data['country']
        return data_dict
    except requests.exceptions.Timeout:
        print("Could not get your location: the server took too long to respond.")
    except requests.exceptions.ConnectionError:
        print("Could not get your location: check your internet connection.")
    except requests.exceptions.RequestException as e:
        print(f"Could not get your location: {e}")
    except (ValueError, KeyError) as e:
        print(f"Could not get your location: unexpected response ({e}).")
    return None


def weather_report(location):
    """Fetch and print the current weather for a location.
    Args:
        location (dict): The location dictionary returned by get_location().
    """
    weather_api = 'https://api.open-meteo.com/v1/forecast'
    
    params = {
            "latitude":  location['lat'],
            "longitude": location['lon'],
            "current": "temperature_2m,weather_code,wind_speed_10m,wind_direction_10m,is_day",
            "timezone": "auto",
        }
    try:
    
        w_response = requests.get(weather_api, params= params, timeout= 10)

        weather_data = w_response.json()
        current_data = weather_data['current']
        unit_data = weather_data['current_units']
        temp = current_data['temperature_2m']
        symbol = unit_data['temperature_2m']
        date, time = current_data['time'].split('T')
        hours, minutes = time.split(':')
        hours = int(hours)
        print(f"Weather Report".center(40, '='))
        print(greetings(hours))
        print(f"Date: {date}, Time: {time}")
        print(f"City :{location['city']}")
        print(f"Region: {location['region']}, Country: {location['country']}")
        print(f"Current Temp: {temp}{symbol}")
        print(f"Current Weather: {weather_code_explain(current_data['weather_code'])}")

    except requests.exceptions.Timeout:
        print("Could not get your Weather Report: the server took too long to respond.")
    except requests.exceptions.ConnectionError:
        print("Could not get your Weather Report: check your internet connection.")
    except requests.exceptions.RequestException as e:
        print(f"Could not get your Weather Report: {e}")
    except (ValueError, KeyError) as e:
        print("The server returned data that isn't valid JSON.")
    return None


def aqi_category(aqi):
    """Return the EPA category name for a US AQI value.
    Args:
        aqi (float): The AQI value.
    Returns:
        str: The category name, such as "Good" or "Unhealthy".
    """
    if aqi <= 50:
         return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"


def aqi_report(location):
    """Fetch and print the current air quality report for a location.
    Args:
        location (dict): The location dictionary returned by get_location().
    """
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    params = {
        "latitude": location['lat'],
        "longitude": location['lon'],
        "current": [
            "us_aqi", "us_aqi_pm2_5", "us_aqi_pm10",
            "pm2_5", "pm10", "carbon_dioxide",
            "nitrogen_dioxide", "sulphur_dioxide", "uv_index"
        ],
    }
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        current = data['current']
        units = data['current_units']

        print('AQI Report'.center(40, '='))
        print(f"Overall AQI: {current['us_aqi']} ({aqi_category(current['us_aqi'])})")
        print(f"PM 2.5 AQI: {current['us_aqi_pm2_5']} ({aqi_category(current['us_aqi_pm2_5'])})")
        print(f"PM 10 AQI: {current['us_aqi_pm10']} ({aqi_category(current['us_aqi_pm10'])})")
        print(f"PM 2.5: {current['pm2_5']}{units['pm2_5']}")
        print(f"PM 10: {current['pm10']}{units['pm10']}")
        print(f"Carbon dioxide: {current['carbon_dioxide']}{units['carbon_dioxide']}")
        print(f"Nitrogen dioxide: {current['nitrogen_dioxide']}{units['nitrogen_dioxide']}")
        print(f"Sulphur dioxide: {current['sulphur_dioxide']}{units['sulphur_dioxide']}")
    
    except requests.exceptions.Timeout:
        print("Could not get your AQI Report: the server took too long to respond.")
    except requests.exceptions.ConnectionError:
        print("Could not get your AQI Report: check your internet connection.")
    except requests.exceptions.RequestException as e:
        print(f"Could not get your AQI Report: {e}")
    except (ValueError, KeyError) as e:
        print("The server returned data that isn't valid JSON.")
    return None


def main():
    """Run the weather and air quality reports for the current location."""
    location = get_location()
    if location is None:
        print("Stopping: location is unavailable.")
        return None
    weather_report(location)
    aqi_report(location)

if __name__ == "__main__":
    main()
