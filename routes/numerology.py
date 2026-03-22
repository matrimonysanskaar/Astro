from fastapi import APIRouter, HTTPException
from models.request_models import NumerologyRequest, NumerologyResponse
from services.numerology_service import get_full_numerology
from utils.date_utils import normalize_date_wrapper
from datetime import datetime

router = APIRouter(prefix="/api", tags=["Numerology"])


@router.post("/numerology", response_model=NumerologyResponse)
async def calculate_numerology(request: NumerologyRequest):
    """
    Calculate numerology numbers for a person
    
    - **name**: Person's full name
    - **birth_date**: Birth date in YYYY-MM-DD format
    """
    try:
        # Use default for missing/invalid date
        valid_birth_date = normalize_date_wrapper(request.birth_date)
        
        result = get_full_numerology(request.name, valid_birth_date)
        return NumerologyResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error calculating numerology: {str(e)}")

