from datetime import datetime
from typing import Tuple, Optional

DEFAULT_DATE = "1990-01-01"

def normalize_date(date_str: str) -> Tuple[bool, Optional[str]]:
    """
    Normalize date string to YYYY-MM-DD format.
    Returns (success: bool, normalized_date: str | None)
    Tries frontend format first (YYYY-MM-DD), then common variants.
    """
    if not date_str or not isinstance(date_str, str):
        return False, None
    
    # Supported formats (prioritize YYYY-MM-DD for frontend)
    formats = [
        '%Y-%m-%d',      # 1990-01-01 (frontend default)
        '%Y/%m/%d',      # 1990/01/01
        '%d-%m-%Y',      # 01-01-1990
        '%d/%m/%Y',      # 01/01/1990
        '%m-%d-%Y',      # 01-01-1990 (US)
        '%m/%d/%Y',      # 01/01/1990 (US)
        '%d-%m-%y',      # 01-01-90
        '%d/%m/%y',      # 01/01/90
    ]
    
    for fmt in formats:
        try:
            dt = datetime.strptime(date_str.strip(), fmt)
            # Validate reasonable date range (1900-2100)
            if 1900 <= dt.year <= 2100:
                return True, dt.strftime('%Y-%m-%d')
        except ValueError:
            continue
    
    return False, None

def normalize_date_wrapper(date_str: str) -> str:
    """
    Wrapper for backward compatibility - returns YYYY-MM-DD or default.
    Used by astrology_service.py and zodiac.py
    """
    success, normalized = normalize_date(date_str)
    if success:
        return normalized
    return get_default_date()

def get_default_date() -> str:
    """
    Default fallback date for missing/invalid inputs.
    """
    return DEFAULT_DATE

__all__ = ['normalize_date', 'normalize_date_wrapper', 'get_default_date']

