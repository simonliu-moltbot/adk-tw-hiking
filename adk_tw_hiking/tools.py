from typing import List, Dict, Optional
import json

# Simulated database of popular Taiwan hiking trails
# Source: Forestry and Nature Conservation Agency (simulated subset)
TRAIL_DB = [
    {
        "name": "象山親山步道 (Xiangshan Hiking Trail)",
        "region": "Taipei",
        "difficulty": "Easy",
        "length_km": 1.5,
        "time_hours": 1.0,
        "features": ["Night View", "Taipei 101", "Stairs"],
        "description": "A short but steep hike offering the best views of the Taipei 101 and city skyline."
    },
    {
        "name": "七星山主東峰登山步道 (Qixingshan Main & East Peak Trail)",
        "region": "Taipei",
        "difficulty": "Moderate",
        "length_km": 4.5,
        "time_hours": 3.0,
        "features": ["Volcano", "Grassland", "Highest Peak in Taipei"],
        "description": "Climb the highest peak in Taipei City within Yangmingshan National Park."
    },
    {
        "name": "草嶺古道 (Caoling Historic Trail)",
        "region": "New Taipei / Yilan",
        "difficulty": "Moderate",
        "length_km": 8.5,
        "time_hours": 4.0,
        "features": ["History", "Silver Grass", "Sea View"],
        "description": "An ancient path connecting New Taipei City and Yilan, famous for silver grass in autumn."
    },
    {
        "name": "無耳茶壺山步道 (Teapot Mountain Trail)",
        "region": "New Taipei",
        "difficulty": "Moderate",
        "length_km": 2.8,
        "time_hours": 2.0,
        "features": ["Sea View", "Mining History", "Rock Scramble"],
        "description": "A scenic trail near Jiufen offering stunning views of the coast and old mining town."
    },
    {
        "name": "合歡山北峰步道 (Hehuan North Peak Trail)",
        "region": "Nantou / Hualien",
        "difficulty": "Moderate",
        "length_km": 4.0,
        "time_hours": 4.0,
        "features": ["High Mountain", "Alpine Scenery", "Sunrise"],
        "description": "A popular high mountain hike, accessible but requires acclimatization."
    },
    {
        "name": "玉山主峰步道 (Yushan Main Peak Trail)",
        "region": "Nantou / Chiayi",
        "difficulty": "Hard",
        "length_km": 21.8,
        "time_hours": 14.0,
        "features": ["Highest Peak in Taiwan", "Permit Required", "Overnight"],
        "description": "The highest peak in Northeast Asia. Requires a permit and usually a stay at Paiyun Lodge."
    },
    {
        "name": "錐麓古道 (Zhuilu Old Trail)",
        "region": "Hualien",
        "difficulty": "Moderate",
        "length_km": 10.3,
        "time_hours": 6.0,
        "features": ["Cliff", "Gorge View", "Permit Required"],
        "description": "A breathtaking trail carved into the cliff face above Taroko Gorge."
    },
    {
        "name": "特富野古道 (Tefuye Historic Trail)",
        "region": "Chiayi",
        "difficulty": "Easy",
        "length_km": 6.32,
        "time_hours": 4.0,
        "features": ["Railway", "Forest", "History"],
        "description": "A gentle trail following an old logging railway through a beautiful cedar forest."
    }
]

def search_trails(keyword: str = "", region: str = "") -> List[Dict]:
    """
    Search for hiking trails in Taiwan by keyword or region.
    
    Args:
        keyword: Search term (e.g., "easy", "view", "mountain").
        region: City or county name (e.g., "Taipei", "Hualien").
        
    Returns:
        List of matching trails.
    """
    results = []
    keyword = keyword.lower()
    region = region.lower()
    
    for trail in TRAIL_DB:
        match_region = region in trail["region"].lower() if region else True
        match_keyword = (
            keyword in trail["name"].lower() or 
            keyword in trail["difficulty"].lower() or
            any(keyword in f.lower() for f in trail["features"]) or
            keyword in trail["description"].lower()
        ) if keyword else True
        
        if match_region and match_keyword:
            results.append(trail)
            
    return results

def get_trail_details(name: str) -> Optional[Dict]:
    """
    Get detailed information about a specific trail.
    
    Args:
        name: The exact or partial name of the trail.
        
    Returns:
        Trail details dictionary or None if not found.
    """
    name = name.lower()
    for trail in TRAIL_DB:
        if name in trail["name"].lower():
            return trail
    return None

def recommend_trail_by_difficulty(difficulty: str) -> List[Dict]:
    """
    Recommend trails based on difficulty level.
    
    Args:
        difficulty: "Easy", "Moderate", or "Hard".
        
    Returns:
        List of trails matching the difficulty.
    """
    return [t for t in TRAIL_DB if t["difficulty"].lower() == difficulty.lower()]
