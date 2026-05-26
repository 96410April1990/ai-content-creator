#!/usr/bin/env python3
"""
Content Generation CLI Tool
Run this script to generate content from the command line
"""

import asyncio
import argparse
import json
from datetime import datetime
import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.main import AIContentCreator

async def main():
    parser = argparse.ArgumentParser(description='AI Content Creator CLI')
    
    parser.add_argument('--platform', 
                       choices=['instagram', 'youtube', 'website', 'email'],
                       required=True,
                       help='Target platform for content')
    
    parser.add_argument('--content-type',
                       required=True,
                       help='Type of content (post, reel, video, blog, etc.)')
    
    parser.add_argument('--topic',
                       help='Specific topic for content generation')
    
    parser.add_argument('--analyze-website',
                       action='store_true',
                       help='Analyze website before generating content')
    
    parser.add_argument('--output',
                       help='Output file for generated content (JSON format)')
    
    parser.add_argument('--schedule-time',
                       help='Schedule content for later (YYYY-MM-DD HH:MM format)')
    
    parser.add_argument('--optimize',
                       action='store_true',
                       help='Use performance optimization')
    
    args = parser.parse_args()
    
    try:
        # Initialize the AI Content Creator
        print("🤖 Initializing AI Content Creator...")
        creator = AIContentCreator()
        
        # Analyze website if requested
        if args.analyze_website:
            print("🌐 Analyzing website...")
            await creator.analyze_website()
            print("✅ Website analysis complete")
        
        # Generate content
        print(f"📝 Generating {args.content_type} content for {args.platform}...")
        
        performance_data = None
        if args.optimize:
            print("📊 Fetching performance data for optimization...")
            performance_data = await creator.performance_tracker.get_performance_data(30)
        
        content = await creator.generate_content(
            platform=args.platform,
            content_type=args.content_type,
            topic=args.topic,
            performance_data=performance_data
        )
        
        print("✅ Content generated successfully!")
        
        # Parse schedule time if provided
        schedule_time = None
        if args.schedule_time:
            try:
                schedule_time = datetime.strptime(args.schedule_time, '%Y-%m-%d %H:%M')
                print(f"⏰ Scheduling for: {schedule_time}")
            except ValueError:
                print("❌ Invalid schedule time format. Use YYYY-MM-DD HH:MM")
                return
        
        # Output content
        if args.output:
            with open(args.output, 'w') as f:
                json.dump(content, f, indent=2, default=str)
            print(f"💾 Content saved to: {args.output}")
        else:
            print("\n" + "="*50)
            print("GENERATED CONTENT")
            print("="*50)
            print(f"Platform: {content['platform']}")
            print(f"Content Type: {content['content_type']}")
            print(f"Topic: {content.get('topic', 'General')}")
            print("-"*50)
            print(content['text'])
            
            if content.get('hashtags'):
                print("-"*50)
                print("Hashtags:", ' '.join(content['hashtags']))
            
            if content.get('visual_suggestions'):
                print("-"*50)
                print("Visual Suggestions:")
                for i, suggestion in enumerate(content['visual_suggestions'], 1):
                    print(f"  {i}. {suggestion}")
            
            print("="*50)
        
        # Publish if not scheduling
        if not schedule_time:
            publish = input("\n🚀 Would you like to publish this content? (y/N): ")
            if publish.lower() in ['y', 'yes']:
                result = await creator.publish_content(content, args.platform)
                if result:
                    print("✅ Content published successfully!")
                else:
                    print("❌ Publishing failed. Check logs for details.")
        else:
            # Schedule the content
            result = await creator.publish_content(content, args.platform, schedule_time)
            if result:
                print("✅ Content scheduled successfully!")
            else:
                print("❌ Scheduling failed. Check logs for details.")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = asyncio.run(main())