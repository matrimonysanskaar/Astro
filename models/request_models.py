from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import date

class PersonDetails(BaseModel):
    name: str = Field(..., min_length=1)
    gender: str
    birth_date: Optional[str] = None
    birth_time: Optional[str] = None
    birth_place: Optional[str] = None

class MatchRequest(BaseModel):
    male: PersonDetails
    female: PersonDetails

class MatchResponse(BaseModel):
    couple: str
    score: int
    category: str
    summary: str
    details: Dict[str, Any]

class NumerologyRequest(BaseModel):
    name: str = Field(..., min_length=1)
    birth_date: Optional[str] = None

class NumerologyResponse(BaseModel):
    name: str
    life_path: int
    destiny_number: int
    soul_urge: int
    personality_number: int
    birth_day_number: int
    challenge_number: int
    pinnacles: Dict[int, int]
    prediction: str

class PartnerRecommendationRequest(BaseModel):
    name: str = Field(..., min_length=1)
    birth_date: str = Field(..., min_length=1)
    gender: str

class PartnerRecommendationResponse(BaseModel):
    user_name: str
    user_gender: str
    user_life_path: int
    user_destiny_number: int
    user_soul_urge: int
    user_prediction: str
    compatible_partners: List[Dict[str, Any]]
    letter_suggestions: List[Dict[str, Any]]
    full_name_suggestions: List[Dict[str, Any]]

