"""
Utility functions for AI Content Creator
"""

import re
import hashlib
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import random

def clean_text(text: str) -> str:
    """
    Clean and normalize text content.
    
    Args:
        text: Raw text to clean
        
    Returns:
        Cleaned text
    """
    if not text:
        return ""
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    
    # Remove special characters but keep emojis and basic punctuation
    text = re.sub(r'[^\w\s\.\,\!\?\:\;\-\(\)\'\"\#\@\u00A0-\uFFFF]', '', text)
    
    return text

def extract_hashtags(text: str) -> List[str]:
    """
    Extract hashtags from text.
    
    Args:
        text: Text containing hashtags
        
    Returns:
        List of hashtags
    """
    hashtag_pattern = r'#\w+'
    return re.findall(hashtag_pattern, text)

def generate_hashtags(topic: str, count: int = 10) -> List[str]:
    """
    Generate relevant hashtags for a topic.
    
    Args:
        topic: Main topic
        count: Number of hashtags to generate
        
    Returns:
        List of generated hashtags
    """
    # Mindfulness and vyayam related hashtags
    base_hashtags = {
        'mindfulness': ['#mindfulness', '#meditation', '#awareness', '#presence', '#mindfulmoments', '#mentalwellness', '#innerpeace', '#mindfullife'],
        'vyayam': ['#vyayam', '#indianfitness', '#traditionalexercise', '#strengthtraining', '#bodyweight', '#ancientsports', '#indianworkout', '#desifit'],
        'meditation': ['#meditation', '#mindfulness', '#innerpeace', '#spirituality', '#calmness', '#breathwork', '#zen', '#mindfulmeditation'],
        'wellness': ['#wellness', '#health', '#wellbeing', '#selfcare', '#holistichealth', '#mentalhealth', '#fitness', '#healthy'],
        'yoga': ['#yoga', '#asana', '#pranayama', '#yogalife', '#namaste', '#yogajourney', '#spirituality', '#balance']
    }
    
    # Find relevant hashtags based on topic
    relevant_tags = []
    topic_lower = topic.lower()
    
    for key, tags in base_hashtags.items():
        if key in topic_lower or topic_lower in key:
            relevant_tags.extend(tags)
    
    # Add general wellness hashtags
    general_tags = ['#motivation', '#inspiration', '#lifestyle', '#wellnessjourney', '#positivevibes', '#selfimprovement']
    relevant_tags.extend(general_tags)
    
    # Remove duplicates and return requested count
    unique_tags = list(set(relevant_tags))
    return random.sample(unique_tags, min(count, len(unique_tags)))

def format_instagram_caption(content: str, hashtags: List[str], max_length: int = 2200) -> str:
    """
    Format content for Instagram caption with hashtags.
    
    Args:
        content: Main caption content
        hashtags: List of hashtags
        max_length: Maximum caption length
        
    Returns:
        Formatted Instagram caption
    """
    hashtag_text = ' '.join(hashtags)
    
    # Calculate available space for content
    available_space = max_length - len(hashtag_text) - 10  # Buffer for spacing
    
    # Truncate content if necessary
    if len(content) > available_space:
        content = content[:available_space-3] + "..."
    
    # Format final caption
    caption = f"{content}\n\n{hashtag_text}"
    
    return caption[:max_length]

def generate_content_id(content: str, platform: str) -> str:
    """
    Generate a unique ID for content.
    
    Args:
        content: Content text
        platform: Target platform
        
    Returns:
        Unique content ID
    """
    timestamp = datetime.now().isoformat()
    content_hash = hashlib.md5(f"{content}{platform}{timestamp}".encode()).hexdigest()[:8]
    return f"{platform}_{content_hash}"

def calculate_optimal_posting_time(historical_data: List[Dict], timezone: str = 'UTC') -> str:
    """
    Calculate optimal posting time based on historical engagement data.
    
    Args:
        historical_data: List of historical engagement data
        timezone: Target timezone
        
    Returns:
        Optimal posting time (HH:MM format)
    """
    if not historical_data:
        # Default optimal times for mindfulness content
        return random.choice(['07:00', '12:00', '18:00', '20:00'])
    
    # Analyze engagement by hour
    hour_engagement = {}
    for data in historical_data:
        if 'posted_time' in data and 'engagement_rate' in data:
            hour = datetime.fromisoformat(data['posted_time']).hour
            if hour not in hour_engagement:
                hour_engagement[hour] = []
            hour_engagement[hour].append(data['engagement_rate'])
    
    # Find hour with highest average engagement
    best_hour = 12  # Default to noon
    best_engagement = 0
    
    for hour, rates in hour_engagement.items():
        avg_engagement = sum(rates) / len(rates)
        if avg_engagement > best_engagement:
            best_engagement = avg_engagement
            best_hour = hour
    
    return f"{best_hour:02d}:00"

def validate_content_length(content: str, platform: str) -> bool:
    """
    Validate content length for specific platforms.
    
    Args:
        content: Content to validate
        platform: Target platform
        
    Returns:
        True if content length is valid
    """
    length_limits = {
        'instagram': 2200,
        'youtube': 5000,  # For descriptions
        'twitter': 280,
        'facebook': 63206,
        'email': 50000,
        'blog': 100000
    }
    
    limit = length_limits.get(platform.lower(), 2200)
    return len(content) <= limit

def extract_key_themes(text: str) -> List[str]:
    """
    Extract key themes from text content.
    
    Args:
        text: Text to analyze
        
    Returns:
        List of key themes
    """
    # Common mindfulness and vyayam themes
    theme_keywords = {
        'mindfulness': ['mindful', 'aware', 'present', 'conscious', 'attention'],
        'meditation': ['meditate', 'breathe', 'calm', 'peace', 'center'],
        'strength': ['strong', 'power', 'muscle', 'build', 'train'],
        'wellness': ['health', 'well', 'balance', 'harmony', 'whole'],
        'traditional': ['ancient', 'traditional', 'indian', 'heritage', 'culture'],
        'exercise': ['workout', 'exercise', 'fitness', 'movement', 'practice']
    }
    
    text_lower = text.lower()
    found_themes = []
    
    for theme, keywords in theme_keywords.items():
        if any(keyword in text_lower for keyword in keywords):
            found_themes.append(theme)
    
    return found_themes

def format_youtube_description(content: str, hashtags: List[str], links: Optional[List[str]] = None) -> str:
    """
    Format content for YouTube video description.
    
    Args:
        content: Main description content
        hashtags: List of hashtags
        links: Optional list of links to include
        
    Returns:
        Formatted YouTube description
    """
    description_parts = [content]
    
    if hashtags:
        description_parts.append(f"\n\nTags: {' '.join(hashtags)}")
    
    if links:
        description_parts.append(f"\n\nLinks:")
        for link in links:
            description_parts.append(f"• {link}")
    
    # Add default links/info
    description_parts.extend([
        "\n\n📱 Follow us for more mindfulness and traditional fitness content:",
        "Instagram: [Your Instagram Handle]",
        "Website: [Your Website URL]",
        "\n#Mindfulness #Vyayam #TraditionalFitness #Wellness"
    ])
    
    return '\n'.join(description_parts)

def get_content_performance_score(metrics: Dict) -> float:
    """
    Calculate a performance score based on engagement metrics.
    
    Args:
        metrics: Dictionary containing engagement metrics
        
    Returns:
        Performance score (0.0 to 1.0)
    """
    # Weights for different metrics
    weights = {
        'likes': 0.3,
        'comments': 0.4,
        'shares': 0.3,
        'views': 0.2,
        'saves': 0.4,
        'click_through_rate': 0.5
    }
    
    # Normalize and calculate weighted score
    total_score = 0
    total_weight = 0
    
    for metric, value in metrics.items():
        if metric in weights and value is not None:
            # Normalize the value (this is a simplified normalization)
            normalized_value = min(value / 1000, 1.0)  # Assuming 1000 as a high baseline
            total_score += normalized_value * weights[metric]
            total_weight += weights[metric]
    
    return total_score / total_weight if total_weight > 0 else 0.0