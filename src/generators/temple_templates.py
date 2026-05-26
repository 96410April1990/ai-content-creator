"""
Temple of Strength Specialized Content Templates
Custom content generation specifically tailored for templeofstrength.in brand voice and themes
"""

import random
from typing import Dict, List

class TempleOfStrengthTemplates:
    """Specialized content templates for Temple of Strength brand."""
    
    def __init__(self):
        self.brand_voice = {
            'tone': 'Inspirational and Spiritual',
            'style': 'Ancient wisdom meets modern application',
            'key_elements': ['warrior mindset', 'traditional practices', 'holistic wellness', 'community']
        }
        
        self.content_pillars = [
            'Vyayam Fundamentals',
            'Movement Therapy', 
            'Desk Warrior Reset',
            'Ancient Wisdom',
            'Warrior Mindset',
            'Community Philosophy',
            'Holistic Approach'
        ]
        
        self.signature_phrases = [
            "Awaken the warrior within you",
            "Ancient wisdom for modern wellness",
            "Reviving India's movement culture",
            "Transform your wellness journey",
            "Embrace the warrior's path",
            "Traditional strength, modern application",
            "From ancient temples to modern life"
        ]
        
        self.vyayam_exercises = [
            'Surya Namaskars', 'Dand (Push-ups)', 'Baithak (Squats)', 
            'Gada swings', 'Mace rotations', 'Chakrasana', 
            'Bhujangasana', 'Hanuman pose', 'Warrior poses',
            'Traditional lunges', 'Spinal waves', 'Joint rotations'
        ]
        
        self.philosophical_concepts = [
            'Dharma in fitness', 'Ahimsa in practice', 'Tapas (discipline)',
            'Satsang (community)', 'Guru-Shishya tradition', 'Seva (service)',
            'Santosha (contentment)', 'Ishvara Pranidhana (surrender)'
        ]
    
    def get_instagram_post_template(self, focus_area: str = 'general') -> Dict:
        """Get Instagram post template for Temple of Strength."""
        
        templates = {
            'vyayam_technique': {
                'hook': f"🏛️ Ancient Vyayam Technique: {random.choice(self.vyayam_exercises)}",
                'body': """
Master this traditional movement that has strengthened warriors for centuries.

🔥 Benefits:
• Builds functional strength
• Improves flexibility
• Enhances mind-body connection
• Connects you to ancient wisdom

💪 Practice Tips:
• Start slow, focus on form
• Breathe deeply throughout
• Honor your body's limits
• Feel the warrior energy within

This is more than exercise - it's a practice that awakens your inner strength.
                """,
                'cta': "Which ancient technique resonates with you most? Share below! 👇",
                'hashtags': ['#TempleOfStrength', '#Vyayam', '#AncientWisdom', '#WarriorMindset', '#TraditionalFitness']
            },
            
            'warrior_mindset': {
                'hook': "⚔️ The Warrior's Daily Practice",
                'body': """
Every warrior knows that true strength begins in the mind.

🧠 Today's Warrior Wisdom:
"Discipline is not about restriction - it's about freedom from limitation."

When you commit to daily practice, you're not just building physical strength. You're cultivating:
• Mental resilience
• Spiritual discipline
• Ancient wisdom
• Modern wellness

The path of the warrior is walked one day at a time, one breath at a time.
                """,
                'cta': "What's your daily warrior practice? Tell us your ritual! 🙏",
                'hashtags': ['#WarriorMindset', '#DailyPractice', '#AncientWisdom', '#TempleOfStrength', '#Discipline']
            },
            
            'desk_warrior': {
                'hook': "💻 From Desk Warrior to Temple Warrior",
                'body': """
Sitting at a desk all day? Your body is craving ancient movement.

🏛️ Quick Desk Warrior Reset (5 minutes):

1. Neck rotations - honor your cervical spine
2. Shoulder blade squeezes - awaken your upper back
3. Spinal twists - revive your core
4. Hip flexor stretches - liberate your hips
5. Deep breathing - connect mind and body

Transform your workspace into a mini temple of strength.
                """,
                'cta': "Which movement helps you most during work? Share your desk warrior tip! 💪",
                'hashtags': ['#DeskWarrior', '#MovementTherapy', '#OfficeWellness', '#TempleOfStrength', '#QuickReset']
            },
            
            'community': {
                'hook': "🤝 The Temple of Strength Community",
                'body': """
In ancient times, warriors trained together. They shared wisdom, supported each other, and grew stronger as one.

Today, we continue this tradition.

🏛️ Our Community Values:
• Mutual support and encouragement
• Sharing ancient wisdom
• Celebrating every victory
• Learning from challenges together

You're not just joining a fitness program - you're becoming part of a warrior lineage that spans centuries.

Welcome to the Temple. Welcome home, warrior.
                """,
                'cta': "Tag a fellow warrior who inspires you! Let's build each other up 🔥",
                'hashtags': ['#TempleOfStrength', '#CommunityWarriors', '#AncientTradition', '#SupportEachOther', '#WarriorFamily']
            }
        }
        
        return templates.get(focus_area, templates['vyayam_technique'])
    
    def get_youtube_video_template(self, video_type: str = 'tutorial') -> Dict:
        """Get YouTube video template for Temple of Strength."""
        
        templates = {
            'vyayam_tutorial': {
                'title': f"Ancient Vyayam Tutorial: Master {random.choice(self.vyayam_exercises)} | Temple of Strength",
                'description': """
🏛️ Welcome to Temple of Strength! Today we're diving deep into traditional vyayam practices.

In this video, you'll learn:
• Proper form and technique
• Historical significance 
• Modern benefits
• Common mistakes to avoid
• Progression variations

This isn't just exercise - it's a connection to thousands of years of warrior wisdom.

🔥 Timestamps:
0:00 - Introduction & Philosophy
2:00 - Technique Breakdown
5:00 - Common Mistakes
7:00 - Progressions
9:00 - Practice Session
12:00 - Wrap-up & Wisdom

Join our community of modern warriors reviving ancient practices!
                """,
                'script_outline': [
                    "Hook: Ancient warriors practiced this...",
                    "Explain the philosophy behind the movement",
                    "Demonstrate proper technique",
                    "Show common mistakes",
                    "Provide progressions",
                    "Lead practice session",
                    "Share warrior wisdom/quote",
                    "Call to action: join community"
                ]
            },
            
            'philosophy': {
                'title': "Warrior Wisdom: Ancient Philosophy for Modern Strength | Temple of Strength",
                'description': """
🙏 Dive deep into the philosophical foundations of traditional strength training.

Today's Topic: How ancient wisdom transforms modern wellness.

We explore:
• The spiritual dimension of physical practice
• Why discipline leads to freedom
• The guru-student tradition
• Building warrior mindset
• Connecting to something greater

This is strength training for body, mind, and spirit.

Perfect for warriors seeking deeper meaning in their practice.
                """,
                'script_outline': [
                    "Welcome to philosophical exploration",
                    "Share ancient story or teaching",
                    "Connect to modern application", 
                    "Practical exercises for mindset",
                    "Community discussion starter",
                    "Closing wisdom"
                ]
            }
        }
        
        return templates.get(video_type, templates['vyayam_tutorial'])
    
    def get_blog_post_template(self, topic: str = 'vyayam_benefits') -> Dict:
        """Get blog post template for Temple of Strength."""
        
        templates = {
            'vyayam_benefits': {
                'title': "The Science Behind Ancient Vyayam: Why Traditional Indian Exercises Work",
                'meta_description': "Discover the proven benefits of traditional vyayam exercises and why ancient Indian fitness methods are perfect for modern wellness goals.",
                'outline': [
                    "Introduction: Ancient wisdom meets modern science",
                    "What is Vyayam? Historical context",
                    "Scientific benefits of traditional exercises",
                    "Vyayam vs. modern fitness: Key differences", 
                    "Getting started: Basic exercises for beginners",
                    "Building your daily practice",
                    "The Temple of Strength approach",
                    "Conclusion: Your warrior journey begins"
                ],
                'key_points': [
                    "Vyayam improves functional movement patterns",
                    "Builds mind-body connection",
                    "Enhances flexibility and strength simultaneously",
                    "Requires minimal equipment",
                    "Suitable for all fitness levels",
                    "Connects practitioners to cultural heritage"
                ]
            },
            
            'warrior_mindset': {
                'title': "Developing a Warrior Mindset: Ancient Principles for Modern Challenges",
                'meta_description': "Learn how traditional warrior philosophy can help you overcome modern challenges and build unshakeable mental strength.",
                'outline': [
                    "The warrior's path in ancient tradition",
                    "Key principles of warrior mindset",
                    "Applying ancient wisdom to modern stress",
                    "Daily practices for mental strength",
                    "Building resilience through discipline",
                    "The role of community and guru",
                    "Your transformation journey",
                    "Next steps with Temple of Strength"
                ]
            }
        }
        
        return templates.get(topic, templates['vyayam_benefits'])
    
    def get_email_newsletter_template(self) -> Dict:
        """Get email newsletter template for Temple of Strength."""
        
        return {
            'subject_lines': [
                "🏛️ Weekly Warrior Wisdom: Ancient Strength for Modern Life",
                "⚔️ Your Temple Practice: This Week's Warrior Challenge", 
                "🙏 From the Temple: Ancient Wisdom, Modern Application",
                "💪 Warrior Weekly: Traditional Techniques for Today's Challenges"
            ],
            'sections': [
                {
                    'title': 'Ancient Technique of the Week',
                    'content': f'Master {random.choice(self.vyayam_exercises)} - complete breakdown and practice tips'
                },
                {
                    'title': 'Warrior Wisdom',
                    'content': 'Philosophical insight for your daily practice'
                },
                {
                    'title': 'Community Spotlight', 
                    'content': 'Celebrating warrior transformations and achievements'
                },
                {
                    'title': 'This Week\'s Challenge',
                    'content': 'Simple practice to integrate ancient wisdom into modern life'
                }
            ],
            'closing': "Remember, every warrior's journey is unique. Honor your practice, trust the process, and keep awakening the warrior within. 🏛️💪"
        }
    
    def get_content_hooks(self, platform: str) -> List[str]:
        """Get attention-grabbing hooks for Temple of Strength content."""
        
        hooks = {
            'instagram': [
                "🏛️ Ancient warriors had a secret...",
                "⚔️ What if I told you strength training started in temples?",
                "💪 This 2000-year-old exercise still works today",
                "🙏 The movement that transforms warriors",
                "🔥 Why ancient Indian fitness beats modern gyms",
                "⚡ Awaken your warrior DNA with this practice",
                "🏛️ From temple to your living room: Ancient strength revealed"
            ],
            
            'youtube': [
                "Ancient Indian warriors were incredibly strong - here's their secret",
                "What modern fitness gets wrong about strength training", 
                "The 2000-year-old exercise that builds warrior strength",
                "Why temple training beats gym training every time",
                "The forgotten art of vyayam - and why you need it",
                "How ancient philosophy transforms your workout"
            ],
            
            'blog': [
                "Modern fitness has forgotten something important...",
                "What ancient warriors knew about strength that we've forgotten",
                "The science behind 2000-year-old exercise methods", 
                "Why traditional Indian fitness is perfect for modern life",
                "The philosophical foundation that makes exercise transformative"
            ]
        }
        
        return hooks.get(platform, hooks['instagram'])
    
    def customize_for_tos(self, base_content: str, platform: str) -> str:
        """Add Temple of Strength specific elements to content."""
        
        # Add signature phrases
        signature = random.choice(self.signature_phrases)
        
        # Platform-specific customization
        if platform == 'instagram':
            return f"{base_content}\n\n✨ {signature}\n\n#TempleOfStrength #AwakenYourWarrior"
        elif platform == 'youtube':
            return f"{base_content}\n\n🏛️ {signature}\n\nJoin the Temple of Strength community for more ancient wisdom!"
        else:
            return f"{base_content}\n\n{signature}"