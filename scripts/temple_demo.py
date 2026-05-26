#!/usr/bin/env python3
"""
Temple of Strength Content Demo
Generate sample content specifically for Temple of Strength brand without API keys
"""

import sys
import os
import random
from datetime import datetime

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.generators.temple_templates import TempleOfStrengthTemplates
from src.utils.helpers import generate_hashtags, format_instagram_caption

def demo_temple_content():
    """Generate sample Temple of Strength content."""
    
    print("🏛️  Temple of Strength - Content Generation Demo")
    print("=" * 60)
    print()
    
    templates = TempleOfStrengthTemplates()
    
    # Demo 1: Instagram Vyayam Post
    print("📱 INSTAGRAM POST DEMO")
    print("-" * 30)
    
    vyayam_post = templates.get_instagram_post_template('vyayam_technique')
    
    content = f"{vyayam_post['hook']}\n\n{vyayam_post['body'].strip()}\n\n{vyayam_post['cta']}"
    
    # Generate Temple-specific hashtags
    tos_hashtags = [
        '#TempleOfStrength', '#Vyayam', '#AncientWisdom', '#WarriorMindset', 
        '#TraditionalFitness', '#IndianExercises', '#Wellness', '#Strength',
        '#MovementCulture', '#HolisticFitness', '#Discipline', '#Transformation',
        '#AwakenTheWarrior', '#FunctionalMovement', '#MindBodyConnection'
    ]
    
    formatted_post = format_instagram_caption(content, tos_hashtags[:12], max_length=2200)
    
    print("Content Preview:")
    print(formatted_post)
    print(f"\nCharacter Count: {len(formatted_post)}")
    print()
    
    # Demo 2: Warrior Mindset Post
    print("⚔️  WARRIOR MINDSET POST DEMO")
    print("-" * 35)
    
    warrior_post = templates.get_instagram_post_template('warrior_mindset')
    warrior_content = f"{warrior_post['hook']}\n\n{warrior_post['body'].strip()}\n\n{warrior_post['cta']}"
    
    warrior_hashtags = [
        '#WarriorMindset', '#TempleOfStrength', '#Discipline', '#AncientWisdom',
        '#MentalStrength', '#SpiritualFitness', '#Transformation', '#Mindfulness',
        '#InnerStrength', '#DailyPractice', '#Philosophy', '#Resilience'
    ]
    
    warrior_formatted = format_instagram_caption(warrior_content, warrior_hashtags[:10])
    print("Content Preview:")
    print(warrior_formatted)
    print()
    
    # Demo 3: YouTube Video Concept
    print("📺 YOUTUBE VIDEO DEMO")
    print("-" * 25)
    
    video_template = templates.get_youtube_video_template('vyayam_tutorial')
    
    print(f"Title: {video_template['title']}")
    print()
    print("Description:")
    print(video_template['description'])
    print()
    print("Script Outline:")
    for i, section in enumerate(video_template['script_outline'], 1):
        print(f"  {i}. {section}")
    print()
    
    # Demo 4: Blog Post Concept
    print("📝 BLOG POST DEMO")
    print("-" * 20)
    
    blog_template = templates.get_blog_post_template('vyayam_benefits')
    
    print(f"Title: {blog_template['title']}")
    print(f"Meta Description: {blog_template['meta_description']}")
    print()
    print("Article Outline:")
    for i, section in enumerate(blog_template['outline'], 1):
        print(f"  {i}. {section}")
    print()
    print("Key Points to Cover:")
    for point in blog_template['key_points']:
        print(f"  • {point}")
    print()
    
    # Demo 5: Email Newsletter
    print("📧 EMAIL NEWSLETTER DEMO")
    print("-" * 30)
    
    newsletter = templates.get_email_newsletter_template()
    
    print(f"Subject Line: {random.choice(newsletter['subject_lines'])}")
    print()
    print("Newsletter Structure:")
    for section in newsletter['sections']:
        print(f"📌 {section['title']}:")
        print(f"   {section['content']}")
        print()
    
    print(f"Closing: {newsletter['closing']}")
    print()
    
    # Demo 6: Content Hooks
    print("🎣 CONTENT HOOKS DEMO")
    print("-" * 25)
    
    print("Instagram Hooks:")
    for hook in templates.get_content_hooks('instagram')[:5]:
        print(f"  • {hook}")
    print()
    
    print("YouTube Hooks:")
    for hook in templates.get_content_hooks('youtube')[:3]:
        print(f"  • {hook}")
    print()
    
    # Demo 7: Brand Voice Analysis
    print("🎭 BRAND VOICE SUMMARY")
    print("-" * 30)
    
    print("Temple of Strength Brand Elements:")
    print(f"• Tone: {templates.brand_voice['tone']}")
    print(f"• Style: {templates.brand_voice['style']}")
    print(f"• Key Elements: {', '.join(templates.brand_voice['key_elements'])}")
    print()
    
    print("Content Pillars:")
    for pillar in templates.content_pillars:
        print(f"  🏛️ {pillar}")
    print()
    
    print("Signature Phrases:")
    for phrase in templates.signature_phrases[:4]:
        print(f"  ✨ {phrase}")
    print()
    
    # Generate content calendar idea
    print("📅 SAMPLE CONTENT CALENDAR")
    print("-" * 35)
    
    calendar_ideas = [
        "Monday: Warrior Mindset Motivation",
        "Tuesday: Vyayam Technique Tutorial", 
        "Wednesday: Desk Warrior Quick Reset",
        "Thursday: Ancient Wisdom & Philosophy",
        "Friday: Community Spotlight & Success",
        "Saturday: Full Practice Session",
        "Sunday: Reflection & Weekly Challenge"
    ]
    
    for day_idea in calendar_ideas:
        print(f"  📅 {day_idea}")
    
    print()
    print("✨ Temple of Strength Content Demo Complete!")
    print()
    print("🚀 Ready to Generate Real Content?")
    print("1. Get OpenAI API key")
    print("2. Set up .env file")
    print("3. Run: python scripts/generate_content.py --platform instagram --content-type post --topic vyayam")
    print()
    print("🏛️ This system is now perfectly tuned for Temple of Strength!")
    print("   • Understands your brand voice")
    print("   • Knows your target audience") 
    print("   • Uses authentic vyayam terminology")
    print("   • Incorporates warrior philosophy")
    print("   • Maintains spiritual connection")

def save_demo_content():
    """Save sample content to files for reference."""
    
    os.makedirs('data/sample_content', exist_ok=True)
    
    templates = TempleOfStrengthTemplates()
    
    # Save sample posts
    sample_content = {
        'instagram_posts': [],
        'youtube_videos': [],
        'blog_posts': [],
        'email_newsletters': []
    }
    
    # Generate sample Instagram posts
    for focus in ['vyayam_technique', 'warrior_mindset', 'desk_warrior', 'community']:
        post = templates.get_instagram_post_template(focus)
        content = f"{post['hook']}\n\n{post['body'].strip()}\n\n{post['cta']}"
        
        tos_hashtags = [
            '#TempleOfStrength', '#Vyayam', '#WarriorMindset', '#AncientWisdom',
            '#TraditionalFitness', '#Wellness', '#Transformation', '#Discipline'
        ]
        
        formatted = format_instagram_caption(content, tos_hashtags)
        
        sample_content['instagram_posts'].append({
            'focus_area': focus,
            'content': formatted,
            'character_count': len(formatted)
        })
    
    # Generate sample YouTube videos
    for video_type in ['vyayam_tutorial', 'philosophy']:
        video = templates.get_youtube_video_template(video_type)
        sample_content['youtube_videos'].append(video)
    
    # Generate sample blog posts
    for topic in ['vyayam_benefits', 'warrior_mindset']:
        blog = templates.get_blog_post_template(topic)
        sample_content['blog_posts'].append(blog)
    
    # Generate newsletter
    sample_content['email_newsletters'].append(templates.get_email_newsletter_template())
    
    # Save to file
    import json
    with open('data/sample_content/temple_of_strength_samples.json', 'w') as f:
        json.dump(sample_content, f, indent=2)
    
    print("💾 Sample content saved to: data/sample_content/temple_of_strength_samples.json")

if __name__ == "__main__":
    demo_temple_content()
    print()
    
    save_choice = input("💾 Save sample content to files? (y/N): ")
    if save_choice.lower() in ['y', 'yes']:
        save_demo_content()