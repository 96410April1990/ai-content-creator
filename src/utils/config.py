"""
Configuration management for AI Content Creator
"""

import os
from typing import Any, Dict, Optional
from dotenv import load_dotenv

class Config:
    """Configuration manager for the AI Content Creator system."""
    
    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize configuration.
        
        Args:
            config_path: Path to .env file (uses default if not provided)
        """
        if config_path:
            load_dotenv(config_path)
        else:
            load_dotenv()
        
        self._config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from environment variables."""
        return {
            # OpenAI Configuration
            'OPENAI_API_KEY': os.getenv('OPENAI_API_KEY'),
            'OPENAI_MODEL': os.getenv('OPENAI_MODEL', 'gpt-4'),
            
            # Website Configuration
            'WEBSITE_URL': os.getenv('WEBSITE_URL'),
            'INSTAGRAM_USERNAME': os.getenv('INSTAGRAM_USERNAME'),
            
            # Instagram API
            'INSTAGRAM_ACCESS_TOKEN': os.getenv('INSTAGRAM_ACCESS_TOKEN'),
            'INSTAGRAM_USER_ID': os.getenv('INSTAGRAM_USER_ID'),
            'INSTAGRAM_APP_ID': os.getenv('INSTAGRAM_APP_ID'),
            'INSTAGRAM_APP_SECRET': os.getenv('INSTAGRAM_APP_SECRET'),
            
            # YouTube API
            'YOUTUBE_API_KEY': os.getenv('YOUTUBE_API_KEY'),
            'YOUTUBE_CLIENT_ID': os.getenv('YOUTUBE_CLIENT_ID'),
            'YOUTUBE_CLIENT_SECRET': os.getenv('YOUTUBE_CLIENT_SECRET'),
            'YOUTUBE_CHANNEL_ID': os.getenv('YOUTUBE_CHANNEL_ID'),
            
            # Database
            'DATABASE_URL': os.getenv('DATABASE_URL', 'sqlite:///ai_content_creator.db'),
            
            # Redis
            'REDIS_URL': os.getenv('REDIS_URL', 'redis://localhost:6379/0'),
            
            # Content Settings
            'MAX_CONTENT_LENGTH': int(os.getenv('MAX_CONTENT_LENGTH', '2200')),
            'MIN_ENGAGEMENT_THRESHOLD': int(os.getenv('MIN_ENGAGEMENT_THRESHOLD', '50')),
            'CONTENT_GENERATION_FREQUENCY': os.getenv('CONTENT_GENERATION_FREQUENCY', 'daily'),
            
            # Analytics
            'GOOGLE_ANALYTICS_ID': os.getenv('GOOGLE_ANALYTICS_ID'),
            'ANALYTICS_UPDATE_FREQUENCY': os.getenv('ANALYTICS_UPDATE_FREQUENCY', 'hourly'),
            
            # ML Optimization
            'LEARNING_RATE': float(os.getenv('LEARNING_RATE', '0.001')),
            'OPTIMIZATION_FREQUENCY': os.getenv('OPTIMIZATION_FREQUENCY', 'weekly'),
            'MIN_DATA_POINTS': int(os.getenv('MIN_DATA_POINTS', '10')),
            
            # Scheduling
            'TIMEZONE': os.getenv('TIMEZONE', 'UTC'),
            'OPTIMAL_POSTING_TIMES': os.getenv('OPTIMAL_POSTING_TIMES', '09:00,13:00,18:00').split(','),
            
            # Content Topics
            'PRIMARY_TOPICS': os.getenv('PRIMARY_TOPICS', 'mindfulness,meditation,vyayam,indian_exercises,strength_training,wellness,mental_health').split(','),
            'SECONDARY_TOPICS': os.getenv('SECONDARY_TOPICS', 'yoga,breathing_techniques,traditional_fitness,holistic_health,stress_relief').split(',')
        }
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value.
        
        Args:
            key: Configuration key
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        return self._config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """
        Set configuration value.
        
        Args:
            key: Configuration key
            value: Configuration value
        """
        self._config[key] = value
    
    def validate_required_keys(self) -> bool:
        """
        Validate that all required configuration keys are present.
        
        Returns:
            True if all required keys are present
        """
        required_keys = [
            'OPENAI_API_KEY',
            'WEBSITE_URL'
        ]
        
        missing_keys = [key for key in required_keys if not self.get(key)]
        
        if missing_keys:
            raise ValueError(f"Missing required configuration keys: {missing_keys}")
        
        return True
    
    def get_topics(self) -> Dict[str, list]:
        """
        Get configured topics for content generation.
        
        Returns:
            Dictionary with primary and secondary topics
        """
        return {
            'primary': self.get('PRIMARY_TOPICS', []),
            'secondary': self.get('SECONDARY_TOPICS', [])
        }
    
    def get_posting_times(self) -> list:
        """
        Get optimal posting times.
        
        Returns:
            List of optimal posting times
        """
        return self.get('OPTIMAL_POSTING_TIMES', ['09:00', '13:00', '18:00'])
    
    def __str__(self) -> str:
        """String representation of configuration (without sensitive data)."""
        safe_config = {k: v for k, v in self._config.items() 
                      if 'KEY' not in k and 'SECRET' not in k and 'TOKEN' not in k}
        return str(safe_config)