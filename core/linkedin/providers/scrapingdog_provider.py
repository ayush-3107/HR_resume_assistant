import os
import requests

from dotenv import load_dotenv

from core.linkedin.providers.base_provider import (
    BaseLinkedInProvider
)

load_dotenv()


class ScrapingDogProvider(
    BaseLinkedInProvider
):

    BASE_URL = (
        "https://api.scrapingdog.com/"
        "linkedin"
    )

    def __init__(self):

        self.api_key = os.getenv(
            "SCRAPINGDOG_API_KEY"
        )

    def fetch_profile(
        self,
        linkedin_url: str
    ):

        params = {
            "api_key": self.api_key,
            "type": "profile",
            "linkId": linkedin_url
        }

        response = requests.get(
            self.BASE_URL,
            params=params
        )

        if response.status_code != 200:

            raise Exception(
                f"LinkedIn fetch failed: "
                f"{response.text}"
            )

        data = response.json()

        print(
            "\n========== RAW API RESPONSE ==========\n"
        )

        print(data)

        return data