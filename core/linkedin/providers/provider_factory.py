from core.linkedin.providers.scrapingdog_provider import (
    ScrapingDogProvider
)


class LinkedInProviderFactory:

    @staticmethod
    def get_provider():

        return ScrapingDogProvider()