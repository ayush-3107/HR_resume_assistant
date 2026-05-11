from pydantic import BaseModel, Field
from typing import List, Optional


class SkillDimension(BaseModel):
    required_skills: List[str] = Field(default_factory=list)
    preferred_skills: List[str] = Field(default_factory=list)
    tools_and_technologies: List[str] = Field(default_factory=list)


class ExperienceDimension(BaseModel):
    minimum_years: Optional[str] = None
    responsibilities: List[str] = Field(default_factory=list)
    domain_experience: List[str] = Field(default_factory=list)


class EducationDimension(BaseModel):
    degrees: List[str] = Field(default_factory=list)
    branches: List[str] = Field(default_factory=list)
    certifications: List[str] = Field(default_factory=list)
    academic_requirements: List[str] = Field(default_factory=list)


class JDStructuredOutput(BaseModel):
    role_title: Optional[str] = None

    skills_match: SkillDimension

    experience_relevance: ExperienceDimension

    education_and_certs: EducationDimension

    communication_quality: List[str] = Field(default_factory=list)

    raw_summary: Optional[str] = None