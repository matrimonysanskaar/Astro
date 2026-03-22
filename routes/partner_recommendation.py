from fastapi import APIRouter, HTTPException
from models.request_models import PartnerRecommendationRequest, PartnerRecommendationResponse
from services.numerology_service import get_partner_recommendations
from utils.date_utils import normalize_date_wrapper
from datetime import datetime

router = APIRouter(prefix="/api", tags=["Partner Recommendation"])


@router.post("/partner-recommendation", response_model=PartnerRecommendationResponse)
async def get_partner_recommendation(request: PartnerRecommendationRequest):
    """
    Generate partner recommendations based on numerology
    
    - **name**: Person's full name
    - **birth_date**: Birth date in YYYY-MM-DD format
    - **gender**: Gender: Male or Female
    """
    try:
        # Use default for missing/invalid date
        valid_birth_date = normalize_date_wrapper(request.birth_date)
        
        result = get_partner_recommendations(
            request.name, 
            valid_birth_date, 
            request.gender
        )
        return PartnerRecommendationResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error generating partner recommendations: {str(e)}")

