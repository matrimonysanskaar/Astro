from fastapi import APIRouter, HTTPException
from models.request_models import MatchRequest, MatchResponse
from services.astrology_service import calculate_match_compatibility
from utils.date_utils import normalize_date_wrapper

router = APIRouter(prefix="/api", tags=["Match"])


@router.post("/match-check", response_model=MatchResponse)
async def check_match(request: MatchRequest):
    """
    Check compatibility between two people
    
    - **male**: Male person's details (name, gender, birth_date, birth_time, birth_place)
    - **female**: Female person's details (name, gender, birth_date, birth_time, birth_place)
    """
    try:
        # Get normalized dates with defaults
        male_birth_date = normalize_date_wrapper(request.male.birth_date)
        female_birth_date = normalize_date_wrapper(request.female.birth_date)
        
        male_data = {
            "name": request.male.name,
            "gender": request.male.gender,
            "birth_date": male_birth_date,
            "birth_time": request.male.birth_time,
            "birth_place": request.male.birth_place
        }
        
        female_data = {
            "name": request.female.name,
            "gender": request.female.gender,
            "birth_date": female_birth_date,
            "birth_time": request.female.birth_time,
            "birth_place": request.female.birth_place
        }
        
        result = calculate_match_compatibility(male_data, female_data)
        return MatchResponse(**result)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error calculating match: {str(e)}")

