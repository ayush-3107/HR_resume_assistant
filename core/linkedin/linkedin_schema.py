from pydantic import BaseModel
from typing import List, Optional


class LinkedInProfile(BaseModel):

    full_name: Optional[str] = None

    headline: Optional[str] = None

    skills: List[str] = []

    experiences: List[str] = []

    education: List[str] = []

    certifications: List[str] = []

    projects: List[str] = []

    summary: Optional[str] = None