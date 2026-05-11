from abc import ABC, abstractmethod


class BaseLinkedInProvider(ABC):

    @abstractmethod
    def fetch_profile(
        self,
        linkedin_url: str
    ):
        pass