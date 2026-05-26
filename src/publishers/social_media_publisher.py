"""
Social Media Publisher for automated content publishing across platforms
"""

import asyncio
import json
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import schedule
import aiohttp
from googleapiclient.discovery import build
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow

from src.utils.config import Config
from src.utils.logger import setup_logger, log_publishing_event
from src.utils.helpers import calculate_optimal_posting_time

logger = setup_logger(__name__)

class SocialMediaPublisher:
    """
    Handles publishing content to various social media platforms with scheduling.
    """
    
    def __init__(self, config: Config):
        """
        Initialize the social media publisher.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.scheduled_posts = []
        
        # Platform publishers
        self.publishers = {
            'instagram': InstagramPublisher(config),
            'youtube': YouTubePublisher(config),
            'website': WebsitePublisher(config),
            'email': EmailPublisher(config)
        }
    
    async def publish(
        self,
        content: Dict[str, Any],
        platform: str,
        schedule_time: Optional[datetime] = None
    ) -> Dict[str, Any]:
        """
        Publish content to specified platform.
        
        Args:
            content: Content dictionary to publish
            platform: Target platform
            schedule_time: Optional scheduled publication time
            
        Returns:
            Publication result
        """
        if platform not in self.publishers:
            raise ValueError(f"Unsupported platform: {platform}")
        
        publisher = self.publishers[platform]
        
        if schedule_time:
            # Schedule for later publication
            return await self._schedule_post(content, platform, schedule_time)
        else:
            # Publish immediately
            return await publisher.publish(content)
    
    async def _schedule_post(
        self,
        content: Dict[str, Any],
        platform: str,
        schedule_time: datetime
    ) -> Dict[str, Any]:
        """
        Schedule a post for later publication.
        
        Args:
            content: Content to schedule
            platform: Target platform
            schedule_time: When to publish
            
        Returns:
            Scheduling result
        """
        scheduled_post = {
            'id': f"{platform}_{datetime.now().timestamp()}",
            'content': content,
            'platform': platform,
            'schedule_time': schedule_time.isoformat(),
            'status': 'scheduled'
        }
        
        self.scheduled_posts.append(scheduled_post)
        
        logger.info(f"Post scheduled for {platform} at {schedule_time}")
        
        return {
            'success': True,
            'scheduled_id': scheduled_post['id'],
            'schedule_time': schedule_time.isoformat(),
            'message': f"Post scheduled for {schedule_time}"
        }
    
    async def process_scheduled_posts(self):
        """Process and publish scheduled posts that are due."""
        
        current_time = datetime.now()
        posts_to_publish = []
        
        # Find posts due for publication
        for post in self.scheduled_posts:
            schedule_time = datetime.fromisoformat(post['schedule_time'])
            if schedule_time <= current_time and post['status'] == 'scheduled':
                posts_to_publish.append(post)
        
        # Publish due posts
        for post in posts_to_publish:
            try:
                publisher = self.publishers[post['platform']]
                result = await publisher.publish(post['content'])
                
                post['status'] = 'published' if result['success'] else 'failed'
                post['published_at'] = current_time.isoformat()
                post['result'] = result
                
                logger.info(f"Scheduled post published: {post['id']}")
                
            except Exception as e:
                post['status'] = 'failed'
                post['error'] = str(e)
                logger.error(f"Failed to publish scheduled post {post['id']}: {str(e)}")
        
        # Remove old scheduled posts
        self.scheduled_posts = [
            post for post in self.scheduled_posts 
            if post['status'] == 'scheduled' or 
            (datetime.now() - datetime.fromisoformat(post.get('published_at', '2020-01-01'))).days < 7
        ]
    
    async def get_optimal_posting_times(self, platform: str) -> List[str]:
        """
        Get optimal posting times for a platform based on audience data.
        
        Args:
            platform: Target platform
            
        Returns:
            List of optimal posting times
        """
        # This would ideally use analytics data
        # For now, return configured optimal times
        return self.config.get_posting_times()
    
    def start_scheduler(self):
        """Start the scheduled post processor."""
        schedule.every(5).minutes.do(lambda: asyncio.create_task(self.process_scheduled_posts()))
        
        logger.info("Post scheduler started")


class InstagramPublisher:
    """Instagram-specific publisher using Instagram Basic Display API."""
    
    def __init__(self, config: Config):
        self.config = config
        self.access_token = config.get('INSTAGRAM_ACCESS_TOKEN')
        self.user_id = config.get('INSTAGRAM_USER_ID')
        self.api_base = "https://graph.instagram.com"
    
    async def publish(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """
        Publish content to Instagram.
        
        Note: Instagram Basic Display API has limited publishing capabilities.
        For full publishing, you'd need Instagram Graph API for Business accounts.
        """
        try:
            content_type = content.get('content_type', 'post')
            
            if content_type == 'post':
                return await self._publish_post(content)
            elif content_type == 'story':
                return await self._publish_story(content)
            else:
                # For reels and other advanced content, return instructions
                return {
                    'success': False,
                    'message': 'Manual publishing required for this content type',
                    'content': content.get('text', ''),
                    'instructions': self._get_manual_publishing_instructions(content)
                }
        
        except Exception as e:
            logger.error(f"Instagram publishing failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'platform': 'instagram'
            }
    
    async def _publish_post(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Publish Instagram post (requires manual intervention for now)."""
        
        # Instagram API publishing is complex and requires business accounts
        # For MVP, we'll return the formatted content for manual posting
        
        return {
            'success': True,
            'message': 'Content prepared for manual Instagram posting',
            'formatted_content': content.get('text', ''),
            'hashtags': content.get('hashtags', []),
            'visual_suggestions': content.get('visual_suggestions', []),
            'instructions': [
                "1. Copy the formatted content below",
                "2. Open Instagram app or Creator Studio",
                "3. Create new post with suggested visuals",
                "4. Paste the content as caption",
                "5. Publish the post"
            ]
        }
    
    async def _publish_story(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Publish Instagram story (manual process)."""
        
        return {
            'success': True,
            'message': 'Story content prepared for manual publishing',
            'slides': content.get('slides', []),
            'instructions': [
                "1. Create story slides based on provided content",
                "2. Add interactive elements as suggested",
                "3. Use visual suggestions for design",
                "4. Publish story series"
            ]
        }
    
    def _get_manual_publishing_instructions(self, content: Dict[str, Any]) -> List[str]:
        """Get instructions for manual publishing."""
        
        content_type = content.get('content_type', 'post')
        
        instructions = {
            'reel': [
                "1. Create video content based on script provided",
                "2. Edit with suggested music and effects",
                "3. Add text overlays as indicated",
                "4. Upload as Reel with provided caption and hashtags"
            ],
            'post': [
                "1. Create or select visual content",
                "2. Use provided caption text",
                "3. Add suggested hashtags",
                "4. Post at optimal time"
            ]
        }
        
        return instructions.get(content_type, ["Follow platform best practices"])


class YouTubePublisher:
    """YouTube publisher using YouTube Data API."""
    
    def __init__(self, config: Config):
        self.config = config
        self.api_key = config.get('YOUTUBE_API_KEY')
        self.client_id = config.get('YOUTUBE_CLIENT_ID')
        self.client_secret = config.get('YOUTUBE_CLIENT_SECRET')
        self.channel_id = config.get('YOUTUBE_CHANNEL_ID')
    
    async def publish(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """
        Publish content to YouTube.
        
        Note: Actual video uploading requires OAuth2 flow and video files.
        This provides formatted content for manual upload.
        """
        try:
            content_type = content.get('content_type', 'video')
            
            if content_type in ['video', 'shorts']:
                return await self._prepare_video_content(content)
            else:
                return {
                    'success': False,
                    'message': 'Unsupported YouTube content type',
                    'platform': 'youtube'
                }
        
        except Exception as e:
            logger.error(f"YouTube publishing failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'platform': 'youtube'
            }
    
    async def _prepare_video_content(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Prepare video content for YouTube upload."""
        
        return {
            'success': True,
            'message': 'YouTube content prepared for upload',
            'title': content.get('title', ''),
            'description': content.get('description', ''),
            'tags': content.get('tags', []),
            'script': content.get('script', {}),
            'thumbnail_suggestions': content.get('thumbnail_suggestions', []),
            'upload_instructions': [
                "1. Record video based on provided script",
                "2. Edit according to script timing",
                "3. Create thumbnail using suggestions",
                "4. Upload to YouTube Studio",
                "5. Use provided title, description, and tags",
                "6. Set appropriate privacy settings"
            ]
        }


class WebsitePublisher:
    """Website/blog publisher."""
    
    def __init__(self, config: Config):
        self.config = config
    
    async def publish(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """
        Publish content to website/blog.
        
        This would integrate with your CMS (WordPress, etc.)
        For now, returns formatted content for manual publishing.
        """
        try:
            content_type = content.get('content_type', 'blog')
            
            if content_type in ['blog', 'snippet']:
                return await self._prepare_blog_content(content)
            else:
                return {
                    'success': False,
                    'message': 'Unsupported website content type'
                }
        
        except Exception as e:
            logger.error(f"Website publishing failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'platform': 'website'
            }
    
    async def _prepare_blog_content(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Prepare blog content for website publishing."""
        
        return {
            'success': True,
            'message': 'Blog content prepared for website',
            'title': content.get('title', ''),
            'content': content.get('content', ''),
            'meta_description': content.get('meta_description', ''),
            'featured_image': content.get('featured_image', ''),
            'internal_links': content.get('internal_links', []),
            'publishing_instructions': [
                "1. Log into your CMS (WordPress, etc.)",
                "2. Create new post/page",
                "3. Add title and content",
                "4. Set meta description for SEO",
                "5. Add featured image",
                "6. Include internal links as suggested",
                "7. Publish or schedule"
            ]
        }


class EmailPublisher:
    """Email newsletter and campaign publisher."""
    
    def __init__(self, config: Config):
        self.config = config
    
    async def publish(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """
        Publish email content.
        
        This would integrate with email service (Mailchimp, ConvertKit, etc.)
        For now, returns formatted content for manual sending.
        """
        try:
            content_type = content.get('content_type', 'newsletter')
            
            if content_type in ['newsletter', 'campaign']:
                return await self._prepare_email_content(content)
            else:
                return {
                    'success': False,
                    'message': 'Unsupported email content type'
                }
        
        except Exception as e:
            logger.error(f"Email publishing failed: {str(e)}")
            return {
                'success': False,
                'error': str(e),
                'platform': 'email'
            }
    
    async def _prepare_email_content(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Prepare email content for sending."""
        
        return {
            'success': True,
            'message': 'Email content prepared for sending',
            'subject_line': content.get('subject_line', ''),
            'preview_text': content.get('preview_text', ''),
            'content': content.get('content', ''),
            'main_cta': content.get('main_cta', ''),
            'sending_instructions': [
                "1. Log into your email service provider",
                "2. Create new campaign/newsletter",
                "3. Use provided subject line and preview text",
                "4. Add email content",
                "5. Set up call-to-action buttons",
                "6. Test email before sending",
                "7. Schedule or send to subscribers"
            ]
        }