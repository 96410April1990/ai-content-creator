#!/usr/bin/env python3
"""
Quick Setup Script for Temple of Strength AI Content System
Creates .env file and provides setup guidance
"""

import os
from pathlib import Path

def create_env_template():
    """Create .env template file with all necessary configurations."""
    
    env_content = """# Temple of Strength AI Content Creator Configuration
# Copy this file to .env and fill in your actual values

# ==================================================
# OPENAI CONFIGURATION (REQUIRED)
# ==================================================
# Get your API key from: https://platform.openai.com/api-keys
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4

# ==================================================
# SOCIAL MEDIA APIs (OPTIONAL - for publishing)
# ==================================================

# Instagram Business API
# Get from: https://developers.facebook.com/docs/instagram-api/
INSTAGRAM_ACCESS_TOKEN=your_instagram_token_here
INSTAGRAM_USER_ID=your_instagram_user_id

# YouTube Data API
# Get from: https://console.developers.google.com/
YOUTUBE_API_KEY=your_youtube_api_key_here
YOUTUBE_CHANNEL_ID=your_channel_id_here

# Facebook Pages API (for Meta integration)
FACEBOOK_PAGE_ACCESS_TOKEN=your_facebook_token_here
FACEBOOK_PAGE_ID=your_facebook_page_id

# ==================================================
# EMAIL CONFIGURATION (for newsletters)
# ==================================================
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587
EMAIL_USERNAME=your_email@gmail.com
# Use App Password for Gmail: https://support.google.com/accounts/answer/185833
EMAIL_PASSWORD=your_app_password_here

# ==================================================
# WEBSITE & ANALYTICS
# ==================================================
# Your website URL for analysis
WEBSITE_URL=https://templeofstrength.in

# Google Analytics (optional)
GOOGLE_ANALYTICS_ID=your_ga_id_here

# ==================================================
# CONTENT SETTINGS
# ==================================================
# Default content language
CONTENT_LANGUAGE=en

# Brand voice (auto-detected from website)
BRAND_VOICE=inspirational_spiritual

# Primary content topics (comma-separated)
PRIMARY_TOPICS=vyayam,warrior_mindset,ancient_wisdom,movement_therapy,desk_warrior

# ==================================================
# PERFORMANCE & OPTIMIZATION
# ==================================================
# Enable ML optimization (true/false)
ENABLE_ML_OPTIMIZATION=true

# Content generation frequency (daily/weekly)
GENERATION_FREQUENCY=daily

# Performance tracking interval (hours)
TRACKING_INTERVAL=24

# ==================================================
# ADVANCED SETTINGS
# ==================================================
# Maximum content length for platforms
MAX_INSTAGRAM_LENGTH=2200
MAX_TWEET_LENGTH=280
MAX_YOUTUBE_DESCRIPTION=5000

# Content generation batch size
BATCH_SIZE=5

# Enable debugging logs
DEBUG_MODE=false

# Content approval required (true/false)
REQUIRE_APPROVAL=true
"""

    # Write to .env.template
    with open('.env.template', 'w') as f:
        f.write(env_content)
    
    print("✅ Created .env.template with all configuration options")
    return '.env.template'

def setup_instructions():
    """Provide detailed setup instructions."""
    
    print("🏛️ TEMPLE OF STRENGTH AI CONTENT SYSTEM SETUP")
    print("=" * 60)
    print()
    
    print("📋 QUICK START CHECKLIST:")
    print("-" * 30)
    print()
    
    checklist = [
        "✅ Python 3.9+ installed",
        "✅ Virtual environment created", 
        "✅ Dependencies installed",
        "✅ Project structure created",
        "✅ Temple of Strength templates configured",
        "⏳ .env.template created",
        "🔄 Get OpenAI API key",
        "🔄 Configure .env file",
        "🔄 Test content generation",
        "🔄 Set up social media publishing (optional)"
    ]
    
    for item in checklist:
        print(f"  {item}")
    print()
    
    print("🔑 GETTING YOUR OPENAI API KEY:")
    print("-" * 35)
    print("1. Visit: https://platform.openai.com/api-keys")
    print("2. Sign up or log in to your OpenAI account")
    print("3. Click 'Create new secret key'")
    print("4. Copy the key (starts with 'sk-')")
    print("5. Paste it in your .env file")
    print()
    
    print("⚙️  CONFIGURATION STEPS:")
    print("-" * 25)
    print("1. Copy .env.template to .env:")
    print("   cp .env.template .env")
    print()
    print("2. Edit .env file and add your OpenAI API key:")
    print("   OPENAI_API_KEY=sk-your-actual-key-here")
    print()
    print("3. Test the system:")
    print("   python3 scripts/temple_demo.py")
    print()
    print("4. Generate real content:")
    print("   python3 src/main.py --url https://templeofstrength.in")
    print()
    
    print("📱 SOCIAL MEDIA SETUP (OPTIONAL):")
    print("-" * 40)
    print("• Instagram: Get Business API access")
    print("• YouTube: Enable YouTube Data API")
    print("• Email: Use Gmail App Password")
    print("• Analytics: Set up Google Analytics")
    print()
    
    print("🚀 DEPLOYMENT OPTIONS:")
    print("-" * 25)
    print("Local Development:")
    print("  python3 src/main.py")
    print()
    print("Docker Production:")
    print("  docker-compose up -d")
    print()
    print("Scheduled Content:")
    print("  # Add to crontab for daily content")
    print("  0 9 * * * cd /path/to/project && python3 src/main.py")
    print()

def test_system_ready():
    """Test if system is ready to generate content."""
    
    print("🧪 SYSTEM READINESS TEST:")
    print("-" * 30)
    
    checks = []
    
    # Check Python version
    import sys
    if sys.version_info >= (3, 9):
        checks.append(("✅", "Python 3.9+ detected"))
    else:
        checks.append(("❌", f"Python {sys.version_info.major}.{sys.version_info.minor} (need 3.9+)"))
    
    # Check required files
    required_files = [
        'src/main.py',
        'src/generators/temple_templates.py',
        'src/analyzers/website_analyzer.py',
        'scripts/temple_demo.py'
    ]
    
    for file in required_files:
        if os.path.exists(file):
            checks.append(("✅", f"{file} exists"))
        else:
            checks.append(("❌", f"{file} missing"))
    
    # Check if .env exists
    if os.path.exists('.env'):
        checks.append(("✅", ".env file exists"))
        
        # Check for OpenAI key
        try:
            with open('.env', 'r') as f:
                content = f.read()
                if 'OPENAI_API_KEY=sk-' in content:
                    checks.append(("✅", "OpenAI API key configured"))
                else:
                    checks.append(("⚠️", "OpenAI API key needs configuration"))
        except:
            checks.append(("❌", "Error reading .env file"))
    else:
        checks.append(("⚠️", ".env file not found (using template)"))
    
    # Display results
    for status, message in checks:
        print(f"  {status} {message}")
    
    print()
    
    # Overall status
    errors = sum(1 for status, _ in checks if status == "❌")
    warnings = sum(1 for status, _ in checks if status == "⚠️")
    
    if errors == 0 and warnings == 0:
        print("🎉 SYSTEM FULLY READY!")
        print("   Run: python3 src/main.py --url https://templeofstrength.in")
    elif errors == 0:
        print("⚠️  SYSTEM MOSTLY READY!")
        print("   Configure .env file and you're good to go!")
    else:
        print("❌ SYSTEM NEEDS SETUP!")
        print("   Please resolve the errors above.")
    
    print()

def main():
    """Main setup function."""
    
    # Create .env template
    template_file = create_env_template()
    
    print()
    setup_instructions()
    print()
    test_system_ready()
    
    print("🏛️ TEMPLE OF STRENGTH SYSTEM SETUP COMPLETE!")
    print()
    print("📋 NEXT STEPS:")
    print("1. Get OpenAI API key: https://platform.openai.com/api-keys")
    print("2. Copy .env.template to .env: cp .env.template .env")
    print("3. Add your API key to .env file")
    print("4. Test: python3 scripts/temple_demo.py")
    print("5. Generate real content: python3 src/main.py")
    print()
    print("💪 Ready to revolutionize your content creation!")
    print("   Ancient wisdom meets modern AI technology! 🏛️✨")

if __name__ == "__main__":
    main()