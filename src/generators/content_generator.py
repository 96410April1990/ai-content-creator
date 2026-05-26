"""
AI Content Generator for multiple platforms and content types
"""

import json
import random
from datetime import datetime
from typing import Dict, List, Optional, Any
import openai

from src.utils.config import Config
from src.utils.logger import setup_logger
from src.utils.helpers import (
    generate_hashtags, format_instagram_caption, 
    format_youtube_description, generate_content_id,
    validate_content_length, extract_key_themes
)

logger = setup_logger(__name__)

class ContentGenerator:
    """
    AI-powered content generator for multiple platforms and formats.
    """
    
    def __init__(self, config: Config):
        """
        Initialize the content generator.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.openai_client = openai.AsyncOpenAI(api_key=config.get('OPENAI_API_KEY'))
        
        # Platform-specific generators
        self.generators = {
            'instagram': {
                'post': self._generate_instagram_post,
                'reel': self._generate_instagram_reel,
                'story': self._generate_instagram_story
            },
            'youtube': {
                'video': self._generate_youtube_video,
                'shorts': self._generate_youtube_shorts
            },
            'website': {
                'blog': self._generate_blog_post,
                'snippet': self._generate_blog_snippet
            },
            'email': {
                'newsletter': self._generate_email_newsletter,
                'campaign': self._generate_email_campaign
            }
        }
    
    async def generate(
        self,
        platform: str,
        content_type: str,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        Generate content for specified platform and type.
        
        Args:
            platform: Target platform (instagram, youtube, website, email)
            content_type: Content type (post, reel, video, blog, etc.)
            brand_analysis: Brand voice and theme analysis
            topic: Specific topic to focus on
            performance_insights: Historical performance insights for optimization
            
        Returns:
            Generated content dictionary
        """
        logger.info(f"Generating {content_type} for {platform}")
        
        if platform not in self.generators:
            raise ValueError(f"Unsupported platform: {platform}")
        
        if content_type not in self.generators[platform]:
            raise ValueError(f"Unsupported content type '{content_type}' for platform '{platform}'")
        
        try:
            # Get generator function
            generator_func = self.generators[platform][content_type]
            
            # Generate content
            content = await generator_func(
                brand_analysis=brand_analysis,
                topic=topic,
                performance_insights=performance_insights
            )
            
            # Add metadata
            content.update({
                'id': generate_content_id(content.get('text', ''), platform),
                'platform': platform,
                'content_type': content_type,
                'generated_at': datetime.now().isoformat(),
                'topic': topic,
                'performance_optimized': performance_insights is not None
            })
            
            logger.info(f"Content generated successfully: ID {content['id']}")
            return content
            
        except Exception as e:
            logger.error(f"Content generation failed: {str(e)}")
            raise
    
    async def _generate_instagram_post(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate Instagram post content."""
        
        # Prepare context for AI
        context = self._build_context(brand_analysis, topic, performance_insights, 'instagram_post')
        
        prompt = f"""
        Create an engaging Instagram post for a mindfulness and traditional Indian fitness (vyayam) brand.

        Context: {context}

        Requirements:
        - Write a compelling caption that inspires action
        - Include a clear value proposition or lesson
        - Use an authentic, warm, and motivational tone
        - Make it actionable with specific tips or exercises
        - Include 3-5 relevant emojis naturally in the text
        - Keep the main caption under 300 words
        - End with a call-to-action question to encourage engagement

        Focus areas for mindfulness/vyayam content:
        - Traditional Indian exercises and their benefits
        - Mindfulness practices and meditation techniques
        - Building mental and physical strength
        - Ancient wisdom for modern wellness
        - Daily routines for mind-body balance

        Return the response in JSON format with:
        {{
            "caption": "main caption text with emojis",
            "call_to_action": "engagement question",
            "key_message": "main takeaway",
            "target_emotion": "primary emotion to evoke"
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.7)
        content_data = json.loads(response)
        
        # Generate hashtags
        hashtags = generate_hashtags(topic or 'mindfulness', count=15)
        
        # Format final caption
        formatted_caption = format_instagram_caption(
            content_data['caption'], 
            hashtags, 
            max_length=self.config.get('MAX_CONTENT_LENGTH', 2200)
        )
        
        return {
            'text': formatted_caption,
            'caption': content_data['caption'],
            'hashtags': hashtags,
            'call_to_action': content_data.get('call_to_action', ''),
            'key_message': content_data.get('key_message', ''),
            'target_emotion': content_data.get('target_emotion', ''),
            'visual_suggestions': await self._generate_visual_suggestions('instagram_post', topic)
        }
    
    async def _generate_instagram_reel(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate Instagram Reel script and content."""
        
        context = self._build_context(brand_analysis, topic, performance_insights, 'instagram_reel')
        
        prompt = f"""
        Create a high-engagement Instagram Reel script for a mindfulness and vyayam brand.

        Context: {context}

        Requirements:
        - Create a 30-60 second video script
        - Include hook, main content, and strong ending
        - Make it visually engaging with clear scene descriptions
        - Include text overlays and voiceover suggestions
        - Focus on quick, actionable tips or demonstrations
        - Use trending audio-friendly format
        - Include strong call-to-action

        Reel formats that work well:
        - "3 Ancient Vyayam Exercises for Modern Strength"
        - "Before vs After: Mindfulness Practice"
        - "Quick Morning Routine for Mental Clarity"
        - "Traditional Technique Tutorial"
        - "Myth vs Truth: Ancient Fitness"

        Return JSON format:
        {{
            "hook": "attention-grabbing opening (first 3 seconds)",
            "script": "full voiceover script with timing",
            "scenes": ["scene 1", "scene 2", "scene 3"],
            "text_overlays": ["overlay 1", "overlay 2"],
            "music_style": "suggested music type",
            "caption": "reel caption",
            "cta": "call to action"
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.8)
        content_data = json.loads(response)
        
        # Generate hashtags for reels
        hashtags = generate_hashtags(topic or 'vyayam', count=20)
        reel_hashtags = ['#reels', '#trending', '#viral', '#fitness', '#mindfulness'] + hashtags[:15]
        
        formatted_caption = format_instagram_caption(
            content_data['caption'], 
            reel_hashtags, 
            max_length=2200
        )
        
        return {
            'text': formatted_caption,
            'script': content_data,
            'hashtags': reel_hashtags,
            'duration': '30-60 seconds',
            'format': 'vertical_video',
            'visual_suggestions': await self._generate_visual_suggestions('instagram_reel', topic)
        }
    
    async def _generate_instagram_story(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate Instagram Story content."""
        
        context = self._build_context(brand_analysis, topic, performance_insights, 'instagram_story')
        
        prompt = f"""
        Create engaging Instagram Story content for a mindfulness and vyayam brand.

        Context: {context}

        Requirements:
        - Create 3-5 story slides
        - Include interactive elements (polls, questions, quizzes)
        - Make it visually appealing with text overlays
        - Keep text short and punchy
        - Include swipe-up or link stickers where appropriate
        - Add engagement stickers and calls-to-action

        Story types that work:
        - Quick tips carousel
        - Behind-the-scenes content
        - Educational series
        - Interactive polls/quizzes
        - User-generated content features

        Return JSON format:
        {{
            "slides": [
                {{
                    "slide_number": 1,
                    "content": "main text content",
                    "visual_description": "background/visual description",
                    "interactive_element": "poll/question/quiz",
                    "stickers": ["sticker1", "sticker2"]
                }}
            ],
            "series_theme": "overall theme",
            "engagement_goal": "primary goal"
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.8)
        content_data = json.loads(response)
        
        return {
            'text': f"Story Series: {content_data.get('series_theme', 'Mindfulness Tips')}",
            'slides': content_data.get('slides', []),
            'series_theme': content_data.get('series_theme', ''),
            'engagement_goal': content_data.get('engagement_goal', ''),
            'format': 'story_slides',
            'visual_suggestions': await self._generate_visual_suggestions('instagram_story', topic)
        }
    
    async def _generate_youtube_video(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate YouTube video content."""
        
        context = self._build_context(brand_analysis, topic, performance_insights, 'youtube_video')
        
        prompt = f"""
        Create a comprehensive YouTube video script and description for a mindfulness and vyayam brand.

        Context: {context}

        Requirements:
        - Create a 10-15 minute video structure
        - Include engaging introduction, main content, and strong conclusion
        - Add clear sections with timestamps
        - Include SEO-optimized title and description
        - Provide thumbnail suggestions
        - Include call-to-actions throughout

        Video formats that perform well:
        - Educational tutorials (How to do traditional exercises)
        - Transformation stories and case studies
        - Ancient wisdom explanations
        - Workout routines and guided sessions
        - Q&A and myth-busting content

        Return JSON format:
        {{
            "title": "SEO-optimized video title",
            "description": "full video description",
            "script_outline": {{
                "intro": "hook and introduction (0-30s)",
                "main_sections": [
                    {{"timestamp": "0:30", "content": "section content"}},
                    {{"timestamp": "3:00", "content": "section content"}}
                ],
                "conclusion": "conclusion and CTA (last 1-2 minutes)"
            }},
            "thumbnail_suggestions": ["suggestion 1", "suggestion 2"],
            "tags": ["tag1", "tag2"],
            "target_duration": "10-15 minutes"
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.6)
        content_data = json.loads(response)
        
        # Generate hashtags for YouTube
        hashtags = generate_hashtags(topic or 'mindfulness', count=10)
        
        # Format description with hashtags and links
        formatted_description = format_youtube_description(
            content_data['description'],
            hashtags,
            links=[self.config.get('WEBSITE_URL')]
        )
        
        return {
            'text': formatted_description,
            'title': content_data['title'],
            'description': formatted_description,
            'script': content_data['script_outline'],
            'hashtags': hashtags,
            'tags': content_data.get('tags', []),
            'thumbnail_suggestions': content_data.get('thumbnail_suggestions', []),
            'target_duration': content_data.get('target_duration', '10-15 minutes'),
            'format': 'long_form_video'
        }
    
    async def _generate_youtube_shorts(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate YouTube Shorts content."""
        
        context = self._build_context(brand_analysis, topic, performance_insights, 'youtube_shorts')
        
        prompt = f"""
        Create a viral YouTube Shorts script for a mindfulness and vyayam brand.

        Context: {context}

        Requirements:
        - 60-second maximum duration
        - Strong hook in first 3 seconds
        - Fast-paced, engaging content
        - Clear visual demonstrations
        - Trending format adaptation
        - Strong call-to-action for subscription

        Trending Shorts formats:
        - "POV: You start doing vyayam daily"
        - "3 signs you need more mindfulness"
        - "Ancient technique that changed my life"
        - "Try this if you're always stressed"
        - "Everyone should know this breathing technique"

        Return JSON format:
        {{
            "title": "catchy shorts title",
            "hook": "first 3 seconds content",
            "main_content": "core content with timing",
            "cta": "subscription/engagement call to action",
            "visual_cues": ["visual direction 1", "visual direction 2"],
            "trending_elements": ["trending aspect 1", "trending aspect 2"]
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.9)
        content_data = json.loads(response)
        
        hashtags = generate_hashtags(topic or 'fitness', count=15)
        shorts_hashtags = ['#shorts', '#viral', '#trending'] + hashtags[:12]
        
        return {
            'text': content_data.get('title', ''),
            'title': content_data['title'],
            'script': content_data,
            'hashtags': shorts_hashtags,
            'duration': '60 seconds max',
            'format': 'vertical_short_video',
            'visual_suggestions': content_data.get('visual_cues', [])
        }
    
    async def _generate_blog_post(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate comprehensive blog post content."""
        
        context = self._build_context(brand_analysis, topic, performance_insights, 'blog_post')
        
        prompt = f"""
        Write a comprehensive, SEO-optimized blog post for a mindfulness and vyayam website.

        Context: {context}

        Requirements:
        - 1500-2500 words
        - SEO-optimized title and meta description
        - Clear structure with H2 and H3 headings
        - Include actionable tips and practical advice
        - Add internal linking opportunities
        - Include call-to-action sections
        - Write in an authoritative yet approachable tone

        Blog post topics that perform well:
        - "Ancient Vyayam Techniques for Modern Fitness Goals"
        - "The Science Behind Traditional Indian Exercises"
        - "Building Mental Resilience Through Mindfulness"
        - "Complete Guide to Starting Your Vyayam Journey"
        - "How Ancient Practices Can Solve Modern Stress"

        Return JSON format:
        {{
            "title": "SEO title",
            "meta_description": "meta description (150-160 chars)",
            "introduction": "engaging introduction paragraph",
            "main_content": "full blog post content with markdown formatting",
            "conclusion": "conclusion with CTA",
            "key_takeaways": ["takeaway 1", "takeaway 2"],
            "internal_link_suggestions": ["suggested internal links"],
            "featured_image_description": "description for featured image"
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.5, max_tokens=4000)
        content_data = json.loads(response)
        
        full_content = f"""# {content_data['title']}

{content_data['introduction']}

{content_data['main_content']}

## Key Takeaways

{chr(10).join(f"- {takeaway}" for takeaway in content_data.get('key_takeaways', []))}

{content_data['conclusion']}
        """
        
        return {
            'text': full_content,
            'title': content_data['title'],
            'meta_description': content_data.get('meta_description', ''),
            'content': full_content,
            'key_takeaways': content_data.get('key_takeaways', []),
            'internal_links': content_data.get('internal_link_suggestions', []),
            'featured_image': content_data.get('featured_image_description', ''),
            'format': 'blog_post',
            'word_count': len(full_content.split())
        }
    
    async def _generate_blog_snippet(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate short blog snippet or excerpt."""
        
        context = self._build_context(brand_analysis, topic, performance_insights, 'blog_snippet')
        
        prompt = f"""
        Create a compelling blog snippet/excerpt for a mindfulness and vyayam website.

        Context: {context}

        Requirements:
        - 200-400 words
        - Engaging and informative
        - Include a strong hook
        - Provide immediate value
        - End with incentive to read more
        - SEO-friendly language

        Return JSON format:
        {{
            "title": "snippet title",
            "content": "main snippet content",
            "hook": "opening hook sentence",
            "cta": "read more call-to-action"
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.6)
        content_data = json.loads(response)
        
        return {
            'text': content_data['content'],
            'title': content_data['title'],
            'content': content_data['content'],
            'hook': content_data.get('hook', ''),
            'cta': content_data.get('cta', ''),
            'format': 'blog_snippet',
            'word_count': len(content_data['content'].split())
        }
    
    async def _generate_email_newsletter(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate email newsletter content."""
        
        context = self._build_context(brand_analysis, topic, performance_insights, 'email_newsletter')
        
        prompt = f"""
        Create an engaging email newsletter for a mindfulness and vyayam community.

        Context: {context}

        Requirements:
        - Compelling subject line
        - Personal, warm tone
        - 3-5 content sections
        - Include actionable tips
        - Add community highlights
        - Clear call-to-action
        - Mobile-friendly format

        Newsletter sections to include:
        - Weekly mindfulness tip
        - Featured exercise or technique
        - Community spotlight or testimonial
        - Upcoming events or content
        - Personal note from instructor

        Return JSON format:
        {{
            "subject_line": "email subject",
            "preview_text": "preview text (50-100 chars)",
            "greeting": "personal greeting",
            "sections": [
                {{"title": "section title", "content": "section content"}},
                {{"title": "section title", "content": "section content"}}
            ],
            "cta": "main call to action",
            "sign_off": "closing and signature"
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.6)
        content_data = json.loads(response)
        
        # Format email content
        email_content = f"{content_data['greeting']}\n\n"
        
        for section in content_data.get('sections', []):
            email_content += f"## {section['title']}\n\n{section['content']}\n\n"
        
        email_content += f"{content_data.get('cta', '')}\n\n{content_data.get('sign_off', '')}"
        
        return {
            'text': email_content,
            'subject_line': content_data['subject_line'],
            'preview_text': content_data.get('preview_text', ''),
            'content': email_content,
            'sections': content_data.get('sections', []),
            'cta': content_data.get('cta', ''),
            'format': 'email_newsletter'
        }
    
    async def _generate_email_campaign(
        self,
        brand_analysis: Optional[Dict] = None,
        topic: Optional[str] = None,
        performance_insights: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """Generate targeted email campaign content."""
        
        context = self._build_context(brand_analysis, topic, performance_insights, 'email_campaign')
        
        prompt = f"""
        Create a targeted email campaign for a mindfulness and vyayam business.

        Context: {context}

        Requirements:
        - Compelling subject line with urgency/curiosity
        - Personalized content
        - Clear value proposition
        - Strong call-to-action
        - Social proof elements
        - Mobile-optimized format

        Campaign types that work:
        - Course launch announcements
        - Workshop registrations
        - Free resource downloads
        - Community challenges
        - Success story features

        Return JSON format:
        {{
            "subject_line": "campaign subject",
            "preview_text": "preview text",
            "main_message": "primary campaign message",
            "value_proposition": "clear value statement",
            "social_proof": "testimonial or statistic",
            "cta_primary": "main call to action",
            "cta_secondary": "secondary call to action",
            "urgency_element": "scarcity or time-sensitive element"
        }}
        """
        
        response = await self._call_openai(prompt, temperature=0.7)
        content_data = json.loads(response)
        
        # Format campaign email
        campaign_content = f"""
{content_data.get('main_message', '')}

{content_data.get('value_proposition', '')}

{content_data.get('social_proof', '')}

{content_data.get('cta_primary', '')}

{content_data.get('urgency_element', '')}

{content_data.get('cta_secondary', '')}
        """.strip()
        
        return {
            'text': campaign_content,
            'subject_line': content_data['subject_line'],
            'preview_text': content_data.get('preview_text', ''),
            'content': campaign_content,
            'main_cta': content_data.get('cta_primary', ''),
            'secondary_cta': content_data.get('cta_secondary', ''),
            'urgency_element': content_data.get('urgency_element', ''),
            'format': 'email_campaign'
        }
    
    def _build_context(
        self,
        brand_analysis: Optional[Dict],
        topic: Optional[str],
        performance_insights: Optional[Dict],
        content_format: str
    ) -> str:
        """Build context string for AI generation."""
        
        context_parts = []
        
        # Add brand voice information
        if brand_analysis and 'brand_voice' in brand_analysis:
            brand_voice = brand_analysis['brand_voice']
            context_parts.append(f"Brand tone: {brand_voice.get('tone', 'inspirational and authentic')}")
            context_parts.append(f"Brand style: {brand_voice.get('style', 'warm and knowledgeable')}")
        
        # Add content pillars
        if brand_analysis and 'content_pillars' in brand_analysis:
            pillars = ', '.join(brand_analysis['content_pillars'])
            context_parts.append(f"Content pillars: {pillars}")
        
        # Add topic
        if topic:
            context_parts.append(f"Specific topic: {topic}")
        
        # Add performance insights
        if performance_insights:
            context_parts.append(f"Performance insights: {performance_insights}")
        
        # Add platform-specific context
        context_parts.append(f"Content format: {content_format}")
        
        # Add general topics from config
        topics = self.config.get_topics()
        all_topics = topics['primary'] + topics['secondary']
        context_parts.append(f"Relevant topics: {', '.join(all_topics[:10])}")
        
        return ' | '.join(context_parts)
    
    async def _generate_visual_suggestions(self, content_type: str, topic: Optional[str]) -> List[str]:
        """Generate visual content suggestions."""
        
        base_visuals = {
            'instagram_post': [
                "Clean, minimalist design with inspiring quote overlay",
                "Step-by-step exercise demonstration photos",
                "Serene nature background with text overlay",
                "Before/after transformation visual"
            ],
            'instagram_reel': [
                "Dynamic exercise demonstration",
                "Quick transition between poses",
                "Split screen before/after effect",
                "Text overlay with key points"
            ],
            'instagram_story': [
                "Interactive poll background",
                "Behind-the-scenes practice session",
                "Quick tip with animated text",
                "User-generated content feature"
            ],
            'youtube_video': [
                "Professional studio setup",
                "Clear exercise demonstration space",
                "Multiple camera angles for form",
                "On-screen graphics and text"
            ]
        }
        
        return base_visuals.get(content_type, ["Professional, clean visual style"])
    
    async def _call_openai(self, prompt: str, temperature: float = 0.7, max_tokens: int = 2000) -> str:
        """Make API call to OpenAI."""
        
        try:
            response = await self.openai_client.chat.completions.create(
                model=self.config.get('OPENAI_MODEL'),
                messages=[
                    {"role": "system", "content": "You are an expert content creator specializing in mindfulness, traditional fitness, and wellness content. Always respond in valid JSON format when requested."},
                    {"role": "user", "content": prompt}
                ],
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            logger.error(f"OpenAI API call failed: {str(e)}")
            raise