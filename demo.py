#!/usr/bin/env python3
"""
Quick Demo Script for AI Content Creator
Demonstrates basic functionality without requiring full API setup
"""

import asyncio
import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.utils.config import Config
from src.utils.helpers import generate_hashtags, format_instagram_caption

def demo_hashtag_generation():
    """Demo hashtag generation functionality."""
    print("🏷️  Hashtag Generation Demo")
    print("=" * 40)
    
    topics = ['mindfulness', 'vyayam', 'meditation', 'wellness', 'strength training']
    
    for topic in topics:
        hashtags = generate_hashtags(topic, count=8)
        print(f"Topic: {topic}")
        print(f"Hashtags: {' '.join(hashtags)}")
        print()

def demo_caption_formatting():
    """Demo Instagram caption formatting."""
    print("📱 Instagram Caption Formatting Demo")
    print("=" * 40)
    
    sample_content = """
    🧘‍♀️ Start your day with this simple mindfulness practice that takes just 5 minutes:

    1. Find a comfortable seated position
    2. Close your eyes and take 3 deep breaths
    3. Focus on the sensation of breathing
    4. When your mind wanders, gently return to your breath
    5. End with gratitude for this moment of peace

    This ancient technique from traditional vyayam practices helps center your mind and prepare you for whatever the day brings. 

    Try it tomorrow morning and notice the difference! ✨
    """
    
    hashtags = generate_hashtags('mindfulness meditation', count=12)
    formatted_caption = format_instagram_caption(sample_content.strip(), hashtags)
    
    print("Original Content:")
    print(sample_content.strip())
    print("\nFormatted Caption:")
    print("-" * 40)
    print(formatted_caption)
    print(f"\nCharacter count: {len(formatted_caption)}")

def demo_config_loading():
    """Demo configuration system."""
    print("⚙️  Configuration System Demo")
    print("=" * 40)
    
    config = Config()
    
    print("Configuration loaded:")
    print(f"• OpenAI Model: {config.get('OPENAI_MODEL')}")
    print(f"• Max Content Length: {config.get('MAX_CONTENT_LENGTH')}")
    print(f"• Primary Topics: {', '.join(config.get('PRIMARY_TOPICS', [])[:5])}")
    print(f"• Optimal Posting Times: {', '.join(config.get_posting_times())}")

def main():
    """Run the demo."""
    print("🤖 AI Content Creator - Quick Demo")
    print("=" * 50)
    print()
    
    print("This demo shows basic functionality without requiring API keys.")
    print("For full functionality, set up your .env file with API credentials.")
    print()
    
    # Run demos
    demo_config_loading()
    print()
    
    demo_hashtag_generation()
    print()
    
    demo_caption_formatting()
    print()
    
    print("✅ Demo completed!")
    print()
    print("Next steps:")
    print("1. Set up your .env file with API keys")
    print("2. Run 'python scripts/generate_content.py --help' for content generation")
    print("3. Use 'make generate' for interactive content creation")
    print("4. Check README.md for full setup instructions")

if __name__ == "__main__":
    main()