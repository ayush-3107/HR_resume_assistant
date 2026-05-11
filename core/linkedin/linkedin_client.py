import os
import requests

from dotenv import load_dotenv

load_dotenv()


class LinkedInClient:

    BASE_URL = (
        "https://linkedin-data-api.p.rapidapi.com/"
        "?linkedin_url="
    )

    def __init__(self):

        self.api_key = os.getenv(
            "RAPIDAPI_KEY"
        )

        self.headers = {
            "x-rapidapi-key": self.api_key,
            "x-rapidapi-host":
            "linkedin-data-api.p.rapidapi.com"
        }

    def fetch_profile(
        self,
        linkedin_url: str
    ):

        url = (
            f"{self.BASE_URL}"
            f"{linkedin_url}"
        )

        response = requests.get(
            url,
            headers=self.headers
        )

        if response.status_code != 200:

            raise Exception(
                f"LinkedIn fetch failed: "
                f"{response.text}"
            )

        return response.json()