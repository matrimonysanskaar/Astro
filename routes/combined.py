from fastapi import APIRouter, HTTPException
from pydantic import Field
from models.combined_models import CombinedRequest, CombinedResponse
from services.numerology_service import get_full_numerology, get_partner_recommendations
from services.astrology_service import calculate_match_compatibility
from utils.date_utils import normalize_date_wrapper
from typing import Dict, Any

router = APIRouter(prefix="/api", tags=["Combined"])

@router.post("/combined", response_model=CombinedResponse)
async def calculate_combined(request: CombinedRequest):
    """
    Combined endpoint: Numerology + Partner Recs for BOTH + Match
    """
    try:
        person1 = request.person1
        partner = request.partner
        
        # Normalize dates with defaults
        person1_birth_date = normalize_date_wrapper(person1.birth_date)
        partner_birth_date = normalize_date_wrapper(partner.birth_date)
        
        # 1. Numerology for BOTH persons
        numerology_person1 = get_full_numerology(person1.name, person1_birth_date)
        numerology_partner = get_full_numerology(partner.name, partner_birth_date)
        
        # 2. Partner recs for BOTH persons
        recs_person1 = get_partner_recommendations(person1.name, person1_birth_date, person1.gender)
        recs_person2 = get_partner_recommendations(partner.name, partner_birth_date, partner.gender)
        
        # 3. Match compatibility
        male_data = {
            "name": person1.name if person1.gender == "Male" else partner.name,
            "gender": person1.gender if person1.gender == "Male" else partner.gender,
            "birth_date": person1_birth_date if person1.gender == "Male" else partner_birth_date,
            "birth_time": getattr(person1, 'birth_time', None) if person1.gender == "Male" else getattr(partner, 'birth_time', None),
            "birth_place": person1.birth_place if person1.gender == "Male" else partner.birth_place
        }
        female_data = {
            "name": partner.name if person1.gender == "Male" else person1.name,
            "gender": partner.gender if person1.gender == "Male" else person1.gender,
            "birth_date": partner_birth_date if person1.gender == "Male" else person1_birth_date,
            "birth_time": getattr(partner, 'birth_time', None) if person1.gender == "Male" else getattr(person1, 'birth_time', None),
            "birth_place": partner.birth_place if person1.gender == "Male" else person1.birth_place
        }
        match_result = calculate_match_compatibility(male_data, female_data)
        
        return CombinedResponse(
            numerology_person1=numerology_person1,
            numerology_partner=numerology_partner,
            partner_recs_person1=recs_person1,
            partner_recs_person2=recs_person2,
            match_result=match_result
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Calculation error: {str(e)}")

