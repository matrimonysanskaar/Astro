from typing import Dict, Tuple
import random
from utils.zodiac import get_zodiac_sign_from_date, calculate_zodiac_compatibility
from services.numerology_service import (
    calculate_life_path,
    calculate_destiny_number,
    calculate_match_compatibility_details
)
from utils.date_utils import normalize_date_wrapper

def calculate_match_compatibility(male_data: Dict, female_data: Dict) -> Dict:
    """
    Calculate match compatibility between two people using ACTUAL numerology.
    Enhanced scoring: 50-100% realistic range.
    """
    
    # Extract dates with defaults
    male_birth_date = normalize_date_wrapper(male_data["birth_date"])
    female_birth_date = normalize_date_wrapper(female_data["birth_date"])
    
    male_name = male_data["name"]
    female_name = female_data["name"]
    
    # 1. Zodiac (25-35%)
    male_zodiac = get_zodiac_sign_from_date(male_birth_date)
    female_zodiac = get_zodiac_sign_from_date(female_birth_date)
    zodiac_score = calculate_zodiac_compatibility(male_zodiac, female_zodiac)
    
    # 2. Numerology details (65-75%)
    numerology_details = calculate_match_compatibility_details(male_name, male_birth_date, female_name, female_birth_date)
    
    # Realistic final score calculation
    numerology_base = numerology_details["overall_score"]
    final_score = int((zodiac_score * 0.25) + (numerology_base * 0.75))
    
    # Ensure realistic range 50-100
    final_score = max(50, min(100, final_score + random.randint(-3, 5)))
    
    # Category & summary
    category, summary = get_category_and_summary(final_score)
    
    couple_name = f"{male_name} & {female_name}"
    
    return {
        "couple": couple_name,
        "score": final_score,
        "category": category,
        "summary": summary,
        "details": {
            "zodiac_match": zodiac_score,
            "life_path_match": numerology_details["life_path"]["score"],
            "destiny_match": numerology_details["destiny"]["score"],
            "male_zodiac": male_zodiac,
            "female_zodiac": female_zodiac,
            "male_life_path": numerology_details["life_path"]["person1"],
            "female_life_path": numerology_details["life_path"]["person2"]
        }
    }

def get_category_and_summary(score: int) -> Tuple[str, str]:
    """Enhanced categories with better summaries"""
    if score >= 95:
        return "Soulmate Connection", "99%+ cosmic alignment - destined partnership"
    elif score >= 85:
        return "Perfect Match", "Exceptional compatibility - rare cosmic harmony"
    elif score >= 75:
        return "Excellent Match", "Outstanding synergy across all dimensions"
    elif score >= 65:
        return "Very Good Match", "Strong foundation with great long-term potential"
    elif score >= 55:
        return "Good Match", "Solid compatibility with mutual growth opportunities"
    else:
        return "Promising Match", "Good base requiring conscious effort"


