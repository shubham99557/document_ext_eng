from pydantic import BaseModel
from typing import List, Dict


class ResumeSchema(BaseModel):

    name: str | None = None
    email: str | None = None
    phone: str | None = None

    skills: List[str] = []

    education: str | None = None

    projects: List[str] = []

    confidence: Dict[str, str]