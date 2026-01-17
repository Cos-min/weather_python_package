import requests
from dotenv import load_dotenv
import os
from pprint import pprint
load_dotenv()

api_key = os.getenv("API_KEY")

class Weather:
    """
    Simple wrapper around the OpenWeatherMap 5-day / 3-hour forecast API.

    This class fetches weather forecast data either by city name or by
    geographic coordinates (latitude and longitude). The response data
    is stored internally and can be accessed in raw or simplified form.

    Parameters
    ----------
        api_key : str
        OpenWeatherMap API key.
        city : str, optional
        City name (e.g. "London", "Athens,GR").
        lat : float, optional
        Latitude of the location.
        lon : float, optional
        Longitude of the location.

    Raises
    ------
        TypeError
        If neither `city` nor both `lat` and `lon` are provided.
        ValueError
        If the API response indicates an error.
    """

    def __init__(self, api_key, city=None, lat=None, lon=None):
        if city:
            r = requests.get(f"http://api.openweathermap.org/data/2.5/forecast?q={city}&units=metric&appid={api_key}")
            self.data = r.json()
        elif lat and lon:
            r = requests.get(f"http://api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&units=metric&appid={api_key}")
            self.data = r.json()
        else:
            raise TypeError("Provie either city or lat and lon.")

        if self.data["cod"] != "200":
            raise ValueError(self.data["message"])

    def next_12_hours(self):
        """
        Retruns a 3-hour data for the next 12 hours as a dict.
        """
        return self.data["list"][:4]

    def next_12_hours_simplified(self):
        """
        Return date, temperature, and sky condition every 3 hours
        for the next 12 hours as tuples.
        """
        simple_data = []
        for dicty in self.data["list"][:4]:
            simple_data.append((dicty["dt_txt"], dicty["main"]["temp"], dicty["weather"][0]["description"]))
        return simple_data



if __name__ == "__main__":
    weather = Weather(api_key=api_key, city="Madrid")
    pprint(weather.next_12_hours_simplified())