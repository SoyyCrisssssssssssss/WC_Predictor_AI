import requests

from src.config.config import API_KEY, BASE_URL


class FootballAPI:

    def __init__(self):

        self.headers = {
            "X-RapidAPI-Key": API_KEY,
            "X-RapidAPI-Host": "sportapi7.p.rapidapi.com"
        }

    def get(self, endpoint, params=None):

        url = BASE_URL + endpoint

        response = requests.get(
            url,
            headers=self.headers,
            params=params
        )

        response.raise_for_status()

        return response.json()