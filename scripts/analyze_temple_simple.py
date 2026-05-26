#!/usr/bin/env python3
"""
Simple Temple of Strength Website Analyzer
Basic analysis without heavy dependencies
"""

import requests
from bs4 import BeautifulSoup
import json
import os
from datetime import datetime

def analyze_temple_of_strength_simple():
    """Simple analysis of Temple of Strength website."""
    
    print("🏛️  Temple of Strength - Website Analysis")
    print("=" * 50)
    print()
    
    website_url = "https://templeofstrength.in/"
    
    try:
        # Quick HTTP check first
        print("🔍 Checking website accessibility...")
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(website_url, timeout=15, headers=headers)
        
        if response.status_code == 200:
            print("✅ Website is accessible")
            
            # Parse the homepage content
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract basic information
            title = soup.find('title')
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            
            print(f"📋 Site Title: {title.text.strip() if title else 'Not found'}")
            print(f"📄 Meta Description: {meta_desc.get('content', 'Not found').strip() if meta_desc else 'Not found'}")
            print()
            
            # Extract main content
            print("📝 Extracting main content...")
            
            # Remove scripts and styles
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            # Get text content
            main_text = soup.get_text()
            # Clean up whitespace
            lines = (line.strip() for line in main_text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            main_text = ' '.join(chunk for chunk in chunks if chunk)
            
            word_count = len(main_text.split())
            
            print(f"📊 Content Statistics:")
            print(f"   • Word count: {word_count:,}")
            print(f"   • Character count: {len(main_text):,}")
            
            # Look for Temple of Strength specific keywords
            tos_keywords = [
                'vyayam', 'gada', 'mace', 'hanuman', 'strength', 'temple', 
                'traditional', 'indian', 'martial', 'warrior', 'spiritual',
                'fitness', 'ancient', 'philosophy', 'discipline', 'training',
                'chalisa', 'functional', 'bodyweight', 'conditioning',
                'mindset', 'resilience', 'hindu', 'tradition'
            ]
            
            found_keywords = []
            main_text_lower = main_text.lower()
            for keyword in tos_keywords:
                if keyword in main_text_lower:
                    count = main_text_lower.count(keyword)
                    found_keywords.append(f"{keyword}({count})")
            
            print(f"🎯 Temple of Strength Keywords Found: {', '.join(found_keywords[:15])}")
            print()
            
            # Extract headings
            headings = []
            for h_tag in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
                heading_text = h_tag.get_text().strip()
                if heading_text and len(heading_text) < 200:  # Reasonable heading length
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
                elif 'twitter.com' in href or 'x.com' in href:
                    social_links['twitter'] = link['href']
            
            if social_links:
                print("🔗 Social Media Links Found:")
                for platform, url in social_links.items():
                    print(f"   • {platform.title()}: {url}")
                print()
            
            # Analyze content themes
            print("🧠 Brand Voice Analysis (Basic):")
            
            # Look for tone indicators
            inspirational_words = ['strength', 'power', 'warrior', 'discipline', 'ancient', 'wisdom', 'spiritual', 'tradition']
            motivational_words = ['transform', 'build', 'develop', 'achieve', 'master', 'overcome', 'challenge']
            educational_words = ['learn', 'technique', 'method', 'practice', 'training', 'exercise', 'philosophy']
            
            inspirational_count = sum(main_text_lower.count(word) for word in inspirational_words)
            motivational_count = sum(main_text_lower.count(word) for word in motivational_words)
            educational_count = sum(main_text_lower.count(word) for word in educational_words)
            
            print(f"   📢 Tone Analysis:")
            print(f"      • Inspirational elements: {inspirational_count} mentions")
            print(f"      • Motivational elements: {motivational_count} mentions")
            print(f"      • Educational elements: {educational_count} mentions")
            
            # Determine dominant tone
            if inspirational_count >= motivational_count and inspirational_count >= educational_count:
                dominant_tone = "Inspirational and Spiritual"
            elif motivational_count >= educational_count:
                dominant_tone = "Motivational and Empowering"
            else:
                dominant_tone = "Educational and Instructional"
            
            print(f"      • Dominant Brand Tone: {dominant_tone}")
            print()
            
            # Generate Temple of Strength specific content recommendations
            print("💡 Content Recommendations for Temple of Strength:")
            
            temple_content_ideas = [
                "🏛️  Daily Vyayam Practices: Traditional exercises for modern life",
                "💪 Gada Training Progressions: From beginner to advanced mace work",
                "🙏 Hanuman Chalisa & Strength: Spiritual power through devotion",
                "⚔️  Warrior Mindset Development: Mental discipline through physical practice",
                "📿 Ancient Wisdom, Modern Application: Timeless strength principles",
                "🏋️  Traditional vs Modern Training: Why ancient methods work",
                "🧘 Mind-Body Integration: Holistic approach to strength",
                "📚 Hindu Philosophy of Strength: Spiritual foundations of power",
                "🎯 Functional Movement Patterns: Real-world strength building",
                "🔥 Temple Routines: Daily practices inspired by tradition"
            ]
            
            for idea in temple_content_ideas:
                print(f"   • {idea}")
            
            print()
            print("🎬 Platform-Specific Content Strategy:")
            print("   • Instagram:")
            print("     - Daily vyayam demonstrations (15-30s videos)")
            print("     - Inspirational quotes with traditional imagery")
            print("     - Before/after transformation posts")
            print("     - Stories: Quick tips and philosophy")
            print()
            print("   • YouTube:")
            print("     - Detailed technique tutorials (10-15 min)")
            print("     - Philosophy discussions (5-10 min)")
            print("     - Full workout sessions (20-30 min)")
            print("     - Shorts: Quick tips and motivational content")
            print()
            print("   • Website/Blog:")
            print("     - In-depth articles on traditional practices")
            print("     - Historical context of vyayam")
            print("     - Scientific backing for ancient methods")
            print("     - Student success stories")
            print()
            print("   • Email Newsletter:")
            print("     - Weekly warrior wisdom")
            print("     - Practice tips and progressions")
            print("     - Community highlights")
            print("     - Philosophical insights")
            
            # Save analysis results
            os.makedirs('data', exist_ok=True)
            analysis_file = 'data/temple_of_strength_analysis.json'
            
            analysis_summary = {
                'website_url': website_url,
                'analysis_date': datetime.now().isoformat(),
                'basic_info': {
                    'title': title.text.strip() if title else None,
                    'meta_description': meta_desc.get('content').strip() if meta_desc else None,
                    'word_count': word_count,
                    'keywords_found': found_keywords,
                    'headings': headings[:20],  # Save first 20 headings
                    'social_links': social_links,
                    'dominant_tone': dominant_tone,
                    'tone_analysis': {
                        'inspirational': inspirational_count,
                        'motivational': motivational_count,
                        'educational': educational_count
                    }
                },
                'brand_insights': {
                    'primary_focus': 'Traditional Indian Strength Training',
                    'spiritual_element': 'Strong connection to Hindu philosophy and Hanuman',
                    'training_methods': 'Vyayam, Gada (mace), traditional bodyweight',
                    'target_audience': 'Fitness enthusiasts interested in traditional practices'
                },
                'content_recommendations': temple_content_ideas
            }
            
            with open(analysis_file, 'w') as f:
                json.dump(analysis_summary, f, indent=2)
            
            print(f"\n💾 Analysis saved to: {analysis_file}")
            print()
            print("✨ Temple of Strength Analysis Complete!")
            print()
            print("🔑 Key Insights:")
            print(f"   • Brand focuses on traditional Indian strength training")
            print(f"   • Strong spiritual/philosophical element")
            print(f"   • Emphasis on ancient wisdom for modern practitioners")
            print(f"   • Community of warriors/practitioners")
            print()
            print("Next steps:")
            print("1. Set up your .env file with OpenAI API key")
            print("2. Use these insights to generate authentic Temple of Strength content")
            print("3. Test content generation with vyayam and traditional fitness topics")
            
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
        print("✅ You can still use the system with Temple of Strength themes!")
        print("The AI Content Creator is pre-configured for traditional fitness content.")
    
    except Exception as e:
        print(f"❌ Analysis failed: {str(e)}")

if __name__ == "__main__":
    analyze_temple_of_strength_simple()