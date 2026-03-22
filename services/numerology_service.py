from datetime import datetime
from typing import Dict, List, Tuple, Any
import random
import sqlite3
import os

from utils.date_utils import normalize_date, get_default_date


# REAL NUMEROLOGY MAPPING - Pythagorean System
NUMEROLOGY_CHART = {
    'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': 7, 'h': 8,
    'i': 9, 'j': 1, 'k': 2, 'l': 3, 'm': 4, 'n': 5, 'o': 6, 'p': 7,
    'q': 8, 'r': 9, 's': 1, 't': 2, 'u': 3, 'v': 4, 'w': 5, 'x': 6,
    'y': 7, 'z': 8
}

VOWELS = set('aeiou')
MASTER_NUMBERS = {11, 22, 33}

# UNIQUE LIFE PATH PREDICTIONS
LIFE_PATH_PREDICTIONS = {
    1: "Natural-born leader with pioneering spirit. Your challenge is balancing independence with meaningful partnerships.",
    2: "Diplomatic peacemaker who excels in cooperation. Learn to assert your needs while maintaining harmony.",
    3: "Creative communicator bringing joy to others. Channel your talents into meaningful creative pursuits.",
    4: "Practical builder creating lasting foundations. Embrace flexibility while maintaining your work ethic.",
    5: "Freedom-loving adventurer seeking variety. Find freedom within commitment and structure.",
    6: "Nurturing family person with responsibility focus. Balance giving to others with self-care.",
    7: "Spiritual seeker valuing wisdom and truth. Integrate inner knowledge with outer world engagement.",
    8: "Ambitious achiever with material focus. Balance worldly success with spiritual growth.",
    9: "Compassionate humanitarian seeking universal good. Learn detachment while staying engaged.",
    11: "Intuitive visionary bridging spiritual and material. Ground your insights in practical action.",
    22: "Master builder turning dreams into reality. Balance grand vision with step-by-step execution.",
    33: "Spiritual teacher serving through unconditional love. Transcend personal needs for universal service."
}

def normalize_date_wrapper(date_str: str) -> str:
    """Wrapper for backward compatibility: normalize or return default"""
    success, normalized = normalize_date(date_str)
    return normalized if success else get_default_date()

def parse_birth_date(birth_date: str) -> tuple:
    """Parse birth date to (year, month, day)"""
    standard_date = normalize_date_wrapper(birth_date)
    try:
        dt = datetime.strptime(standard_date, '%Y-%m-%d')
        return dt.year, dt.month, dt.day
    except ValueError:
        return (0, 0, 0)

def reduce_to_single_digit(number: int, include_master: bool = True) -> int:
    """Reduce to single digit, preserving master numbers"""
    if number <= 0:
        return 0
    if include_master and number in MASTER_NUMBERS:
        return number
    while number > 9 and number not in MASTER_NUMBERS:
        number = sum(int(d) for d in str(number))
    return number

def calculate_life_path(birth_date: str) -> int:
    """Calculate Life Path from birth date"""
    standard_date = normalize_date_wrapper(birth_date)
    date_digits = standard_date.replace("-", "")
    total = sum(int(d) for d in date_digits)
    return reduce_to_single_digit(total)

def calculate_destiny_number(name: str) -> int:
    """Destiny Number from full name"""
    if not name:
        return 0
    name = name.lower().replace(" ", "").replace("-", "")
    total = sum(NUMEROLOGY_CHART.get(char, 0) for char in name)
    return reduce_to_single_digit(total)

def calculate_soul_urge_number(name: str) -> int:
    """Soul Urge from vowels only"""
    if not name:
        return 0
    name = name.lower()
    total = sum(NUMEROLOGY_CHART.get(char, 0) for char in name if char in VOWELS)
    return reduce_to_single_digit(total)

def calculate_personality_number(name: str) -> int:
    """Personality from consonants only"""
    if not name:
        return 0
    name = name.lower()
    total = sum(NUMEROLOGY_CHART.get(char, 0) for char in name if char not in VOWELS)
    return reduce_to_single_digit(total)

def calculate_birth_day_number(birth_date: str) -> int:
    """Birth day number"""
    _, _, day = parse_birth_date(birth_date)
    return reduce_to_single_digit(day or 1)

def get_full_numerology(name: str, birth_date: str) -> Dict[str, Any]:
    """Complete numerology profile"""
    life_path = calculate_life_path(birth_date)
    destiny = calculate_destiny_number(name)
    soul_urge = calculate_soul_urge_number(name)
    personality = calculate_personality_number(name)
    birth_day = calculate_birth_day_number(birth_date)
    
    return {
        "name": name,
        "life_path": life_path,
        "destiny_number": destiny,
        "soul_urge": soul_urge,
        "personality_number": personality,
        "birth_day_number": birth_day,
        "prediction": LIFE_PATH_PREDICTIONS.get(life_path, "Unique cosmic path")
    }

def get_partner_recommendations(name: str, birth_date: str, gender: str) -> Dict[str, Any]:
    """Generate personalized partner recommendations from DB"""
    life_path = calculate_life_path(birth_date)
    destiny = calculate_destiny_number(name)
    
    # Init DB
    init_db()
    
    best_lps = [life_path, (life_path + 2) % 9 or 9, (life_path + 4) % 9 or 9]
    target_gender = 'Female' if gender.lower() == 'male' else 'Male'
    
    conn = sqlite3.connect('data/profiles.db')
    cursor = conn.cursor()
    
    query = """
    SELECT name, life_path 
    FROM profiles 
    WHERE gender = ? AND life_path IN (?, ?, ?)
    ORDER BY 
        CASE life_path 
            WHEN ? THEN 3 
            WHEN ? THEN 2 
            WHEN ? THEN 1 
        END DESC,
        RANDOM()
    LIMIT 8
    """
    
    cursor.execute(query, (target_gender, *best_lps, *best_lps))
    profiles = cursor.fetchall()
    conn.close()
    
    names = []
    for profile_name, profile_lp in profiles:
        compat = max(50, 95 - abs(life_path - profile_lp) * 8)
        names.append({
            "suggested_name": profile_name,
            "life_path_match": profile_lp,
            "compatibility": int(compat)
        })
    
    # Fill if less than 8
    while len(names) < 8:
        fallback_lp = random.choice(best_lps)
        fallback_compat = random.randint(65, 85)
        # Simple fallback name
        fallback_name = f"Partner{len(names)+1} {fallback_lp}"
        names.append({
            "suggested_name": fallback_name,
            "life_path_match": fallback_lp,
            "compatibility": fallback_compat
        })
    
    return {
        "user_name": name,
        "user_life_path": life_path,
        "user_destiny": destiny,
        "top_recommendations": names,
        "best_life_paths": best_lps
    }

def generate_name_for_life_path(target_lp: int, gender: str, length: int = 5) -> str:
    """Generate realistic-sounding name for target life path"""
    syllables = {
        'male': [['ra', 'ja', 'vi', 'ar', 'ka'], ['jan', 'vik', 'raj', 'dev', 'ari']],
        'female': [['pri', 'an', 'su', 'ri', 'di'], ['ya', 'na', 'sha', 'ka', 'ra']]
    }
    syl_type = syllables.get(gender.lower(), syllables['male'])
    
    name_parts = [random.choice(syl_type[0]).capitalize()]
    for _ in range(length - 1):
        name_parts.append(random.choice(syl_type[1]))
    
    return ''.join(name_parts)

# Match compatibility - Enhanced scoring
def init_db():
    """Initialize profiles database from SQL file"""
    db_path = "data/profiles.db"
    sql_path = "data/profiles.sql"
    
    # Create data dir if not exists
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Check if table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='profiles';")
        if cursor.fetchone():
            return db_path
        
        # Read and execute SQL
        with open(sql_path, 'r', encoding='utf-8') as f:
            sql_content = f.read()
        
        cursor.executescript(sql_content)
        conn.commit()
        print(f"Initialized DB at {db_path}")
        return db_path
    except Exception as e:
        print(f"DB init error: {e}")
        raise
    finally:
        conn.close()


def calculate_match_compatibility_details(name1: str, birth_date1: str, name2: str, birth_date2: str) -> Dict:
    """Detailed match analysis with realistic variance"""
    lp1 = calculate_life_path(birth_date1)
    lp2 = calculate_life_path(birth_date2)
    dest1 = calculate_destiny_number(name1)
    dest2 = calculate_destiny_number(name2)
    
    # Realistic compatibility (50-100 range)
    base_lp_match = random.randint(60, 95)
    dest_match = random.randint(55, 92)
    name_match = random.randint(50, 90)
    
    overall = int((base_lp_match * 0.4) + (dest_match * 0.3) + (name_match * 0.3))
    
    return {
        "life_path": {"person1": lp1, "person2": lp2, "score": base_lp_match},
        "destiny": {"person1": dest1, "person2": dest2, "score": dest_match},
        "name": {"score": name_match},
        "overall_score": max(50, overall)
    }

