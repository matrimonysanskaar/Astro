from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

class Person(BaseModel):
    name: str
    birth_date: Optional[str] = None
    gender: str
    birth_place: str = Field(..., description="Birth place/city")
    birth_time: Optional[str] = None

class CombinedRequest(BaseModel):
    person1: Person
    partner: Person

class CombinedResponse(BaseModel):
    numerology_person1: Dict[str, Any]
    numerology_partner: Dict[str, Any]
    partner_recs_person1: Dict[str, Any]
    partner_recs_person2: Dict[str, Any]
    match_result: Dict[str, Any]

