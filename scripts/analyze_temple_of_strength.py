#!/usr/bin/env python3
"""
Temple of Strength Website Analyzer
Specialized analysis for templeofstrength.in to understand brand voice and content themes
"""

import asyncio
import requests
from bs4 import BeautifulSoup
import json
import sys
import os
from datetime import datetime

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.analyzers.website_analyzer import WebsiteAnalyzer
from src.utils.config import Config
from src.utils.helpers import extract_key_themes, clean_text

async def analyze_temple_of_strength():
    """Analyze the Temple of Strength website specifically."""
    
    print("🏛️  Temple of Strength - Website Analysis")
    print("=" * 50)
    print()
    
    website_url = "https://templeofstrength.in/"
    
    try:
        # Quick HTTP check first
        print("🔍 Checking website accessibility...")
        response = requests.get(website_url, timeout=10)
        
        if response.status_code == 200:
            print("✅ Website is accessible")
            
            # Parse the homepage content
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract basic information
            title = soup.find('title')
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            
            print(f"📋 Site Title: {title.text if title else 'Not found'}")
            print(f"📄 Meta Description: {meta_desc.get('content', 'Not found') if meta_desc else 'Not found'}")
            print()
            
            # Extract main content
            print("📝 Extracting main content...")
            
            # Remove scripts and styles
            for script in soup(["script", "style", "nav", "footer"]):
                script.decompose()
            
            # Get text content
            main_text = clean_text(soup.get_text())
            word_count = len(main_text.split())
            
            print(f"📊 Content Statistics:")
            print(f"   • Word count: {word_count:,}")
            print(f"   • Character count: {len(main_text):,}")
            
            # Extract key themes
            themes = extract_key_themes(main_text)
            print(f"   • Detected themes: {', '.join(themes) if themes else 'None detected'}")
            print()
            
            # Look for specific Temple of Strength keywords
            tos_keywords = [
                'vyayam', 'gada', 'mace', 'hanuman', 'strength', 'temple', 
                'traditional', 'indian', 'martial', 'warrior', 'spiritual',
                'fitness', 'ancient', 'philosophy', 'discipline', 'training'
            ]
            
            found_keywords = []
            main_text_lower = main_text.lower()
            for keyword in tos_keywords:
                if keyword in main_text_lower:
                    found_keywords.append(keyword)
            
            print(f"🎯 Temple of Strength Keywords Found: {', '.join(found_keywords[:10])}")
            print()
            
            # Extract headings
            headings = []
            for h_tag in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
                heading_text = clean_text(h_tag.get_text())
                if heading_text:
                    headings.append(heading_text)
            
            print(f"📖 Page Headings ({len(headings)} found):")
            for i, heading in enumerate(headings[:10], 1):  # Show first 10
                print(f"   {i}. {heading}")
            if len(headings) > 10:
                print(f"   ... and {len(headings) - 10} more")
            print()
            
            # Look for social media links
            social_links = {}
            for link in soup.find_all('a', href=True):
                href = link['href'].lower()
                if 'instagram.com' in href:
                    social_links['instagram'] = link['href']
                elif 'youtube.com' in href or 'youtu.be' in href:
                    social_links['youtube'] = link['href']
                elif 'facebook.com' in href:
                    social_links['facebook'] = link['href']
                elif 'twitter.com' in href:
                    social_links['twitter'] = link['href']
            
            if social_links:
                print("🔗 Social Media Links Found:")
                for platform, url in social_links.items():
                    print(f"   • {platform.title()}: {url}")
                print()
            
            # Now run the full AI analysis
            print("🤖 Running AI Analysis...")
            config = Config()
            analyzer = WebsiteAnalyzer(config)
            
            full_analysis = await analyzer.analyze(website_url)
            
            print("✅ AI Analysis Complete!")
            print()
            
            # Display AI insights
            if 'ai_analysis' in full_analysis:
                ai_analysis = full_analysis['ai_analysis']
                
                print("🧠 AI Brand Analysis:")
                
                # Brand Voice
                if 'brand_voice' in ai_analysis:
                    brand_voice = ai_analysis['brand_voice']
                    print(f"   📢 Brand Tone: {brand_voice.get('tone', 'Not analyzed')}")
                    print(f"   ✍️  Writing Style: {brand_voice.get('style', 'Not analyzed')}")
                
                # Content Pillars
                if 'content_pillars' in ai_analysis:
                    pillars = ai_analysis['content_pillars']
                    print(f"   🏗️  Content Pillars:")
                    for i, pillar in enumerate(pillars[:5], 1):
                        print(f"      {i}. {pillar}")
                
                # Target Audience
                if 'target_audience' in ai_analysis:
                    audience = ai_analysis['target_audience']
                    print(f"   🎯 Target Audience: {audience.get('primary', 'Not analyzed')}")
                
                print()
            
            # Generate content recommendations
            print("💡 Content Recommendations for Temple of Strength:")
            
            temple_content_ideas = [
                "🏛️  Ancient Vyayam techniques for modern practitioners",
                "💪 Gada (mace) training progressions for beginners",
                "🙏 Spiritual aspects of traditional Indian strength training",
                "⚔️  Warrior mindset development through physical practice",
                "📿 Hanuman Chalisa and its connection to strength",
                "🏋️  Traditional vs modern strength training methods",
                "🧘 Mental discipline through physical challenges",
                "📚 Philosophy of strength in Hindu tradition",
                "🎯 Functional fitness through ancient practices",
                "🔥 Daily routines inspired by temple traditions"
            ]
            
            for idea in temple_content_ideas:
                print(f"   • {idea}")
            
            print()
            print("🎬 Content Types that would work well:")
            print("   • Instagram: Daily vyayam demonstrations")
            print("   • YouTube: Detailed technique tutorials")
            print("   • Blog: Philosophy and history of practices")
            print("   • Email: Weekly warrior wisdom newsletters")
            
            # Save analysis results
            analysis_file = 'data/temple_of_strength_analysis.json'
            os.makedirs('data', exist_ok=True)
            
            analysis_summary = {
                'website_url': website_url,
                'analysis_date': datetime.now().isoformat(),
                'basic_info': {
                    'title': title.text if title else None,
                    'meta_description': meta_desc.get('content') if meta_desc else None,
                    'word_count': word_count,
                    'themes': themes,
                    'keywords_found': found_keywords,
                    'headings': headings[:20],  # Save first 20 headings
                    'social_links': social_links
                },
                'ai_analysis': full_analysis.get('ai_analysis', {}),
                'content_recommendations': temple_content_ideas
            }
            
            with open(analysis_file, 'w') as f:
                json.dump(analysis_summary, f, indent=2)
            
            print(f"\n💾 Analysis saved to: {analysis_file}")
            print()
            print("✨ Ready to generate Temple of Strength content!")
            print()
            print("Next steps:")
            print("1. Set up your .env file with OpenAI API key")
            print("2. Run: python scripts/generate_content.py --platform instagram --content-type post --topic vyayam")
            print("3. Use the analysis insights to create authentic content")
            
        else:
            print(f"❌ Website returned status code: {response.status_code}")
            
    except requests.RequestException as e:
        print(f"❌ Error accessing website: {str(e)}")
        print()
        print("This might be due to:")
        print("• Website being temporarily down")
        print("• Network connectivity issues") 
        print("• Website blocking automated requests")
        print()
        print("You can still use the system by:")
        print("1. Setting up your .env file")
        print("2. Manually providing brand information")
        print("3. Generating content based on Temple of Strength themes")
    
    except Exception as e:
        print(f"❌ Analysis failed: {str(e)}")

if __name__ == "__main__":
    asyncio.run(analyze_temple_of_strength())