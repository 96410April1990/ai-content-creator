"""
AI Content Creator - Main Application
This is the main entry point for the AI Content Creator system.
"""

import os
import asyncio
from datetime import datetime
from typing import Dict, List, Optional

from src.analyzers.website_analyzer import WebsiteAnalyzer
from src.generators.content_generator import ContentGenerator
from src.publishers.social_media_publisher import SocialMediaPublisher
from src.analytics.performance_tracker import PerformanceTracker
from src.optimizers.ml_optimizer import MLOptimizer
from src.utils.config import Config
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

class AIContentCreator:
    """
    Main orchestrator for the AI Content Creator system.
    Coordinates website analysis, content generation, publishing, and optimization.
    """
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize the AI Content Creator system."""
        self.config = Config(config_path)
        self.website_analyzer = WebsiteAnalyzer(self.config)
        self.content_generator = ContentGenerator(self.config)
        self.publisher = SocialMediaPublisher(self.config)
        self.performance_tracker = PerformanceTracker(self.config)
        self.optimizer = MLOptimizer(self.config)
        
        logger.info("AI Content Creator system initialized")
    
    async def analyze_website(self, url: Optional[str] = None) -> Dict:
        """
        Analyze the website to understand brand voice and content themes.
        
        Args:
            url: Website URL to analyze (uses config default if not provided)
            
        Returns:
            Dict containing analysis results
        """
        website_url = url or self.config.get('WEBSITE_URL')
        logger.info(f"Starting website analysis for: {website_url}")
        
        try:
            analysis = await self.website_analyzer.analyze(website_url)
            logger.info("Website analysis completed successfully")
            return analysis
        except Exception as e:
            logger.error(f"Website analysis failed: {str(e)}")
            raise
    
    async def generate_content(
        self, 
        platform: str, 
        content_type: str,
        topic: Optional[str] = None,
        performance_data: Optional[Dict] = None
    ) -> Dict:
        """
        Generate content for a specific platform and content type.
        
        Args:
            platform: Target platform (instagram, youtube, website, email)
            content_type: Type of content (post, reel, video, blog, newsletter)
            topic: Specific topic to focus on (optional)
            performance_data: Historical performance data for optimization
            
        Returns:
            Generated content dictionary
        """
        logger.info(f"Generating {content_type} content for {platform}")
        
        try:
            # Get website analysis for brand voice
            brand_analysis = await self.website_analyzer.get_cached_analysis()
            
            # Get performance insights if available
            performance_insights = None
            if performance_data:
                performance_insights = await self.optimizer.analyze_performance(performance_data)
            
            # Generate content
            content = await self.content_generator.generate(
                platform=platform,
                content_type=content_type,
                brand_analysis=brand_analysis,
                topic=topic,
                performance_insights=performance_insights
            )
            
            logger.info(f"Content generated successfully for {platform} {content_type}")
            return content
            
        except Exception as e:
            logger.error(f"Content generation failed: {str(e)}")
            raise
    
    async def publish_content(self, content: Dict, platform: str, schedule_time: Optional[datetime] = None) -> bool:
        """
        Publish content to the specified platform.
        
        Args:
            content: Content dictionary to publish
            platform: Target platform
            schedule_time: Optional scheduled publication time
            
        Returns:
            Success status
        """
        logger.info(f"Publishing content to {platform}")
        
        try:
            result = await self.publisher.publish(
                content=content,
                platform=platform,
                schedule_time=schedule_time
            )
            
            if result['success']:
                # Track the published content for performance monitoring
                await self.performance_tracker.track_content(
                    content=content,
                    platform=platform,
                    post_id=result.get('post_id')
                )
                logger.info(f"Content published successfully to {platform}")
            
            return result['success']
            
        except Exception as e:
            logger.error(f"Content publishing failed: {str(e)}")
            return False
    
    async def analyze_performance(self, days_back: int = 7) -> Dict:
        """
        Analyze performance metrics for recent content.
        
        Args:
            days_back: Number of days to look back for analysis
            
        Returns:
            Performance analysis results
        """
        logger.info(f"Analyzing performance for last {days_back} days")
        
        try:
            performance_data = await self.performance_tracker.get_performance_data(days_back)
            analysis = await self.optimizer.analyze_performance_trends(performance_data)
            
            logger.info("Performance analysis completed")
            return analysis
            
        except Exception as e:
            logger.error(f"Performance analysis failed: {str(e)}")
            raise
    
    async def optimize_content_strategy(self) -> Dict:
        """
        Use ML to optimize future content generation based on performance data.
        
        Returns:
            Optimization recommendations
        """
        logger.info("Starting content strategy optimization")
        
        try:
            # Get recent performance data
            performance_data = await self.performance_tracker.get_all_performance_data()
            
            # Train/update the optimization model
            optimization_results = await self.optimizer.optimize_strategy(performance_data)
            
            logger.info("Content strategy optimization completed")
            return optimization_results
            
        except Exception as e:
            logger.error(f"Content strategy optimization failed: {str(e)}")
            raise
    
    async def create_and_publish_content(
        self, 
        platform: str, 
        content_type: str,
        topic: Optional[str] = None,
        schedule_time: Optional[datetime] = None
    ) -> Dict:
        """
        End-to-end content creation and publishing workflow.
        
        Args:
            platform: Target platform
            content_type: Type of content to create
            topic: Optional specific topic
            schedule_time: Optional scheduled publication time
            
        Returns:
            Workflow results
        """
        logger.info(f"Starting end-to-end workflow for {platform} {content_type}")
        
        try:
            # Get recent performance data for optimization
            recent_performance = await self.performance_tracker.get_performance_data(days_back=30)
            
            # Generate optimized content
            content = await self.generate_content(
                platform=platform,
                content_type=content_type,
                topic=topic,
                performance_data=recent_performance
            )
            
            # Publish the content
            success = await self.publish_content(
                content=content,
                platform=platform,
                schedule_time=schedule_time
            )
            
            return {
                'success': success,
                'content': content,
                'platform': platform,
                'content_type': content_type,
                'scheduled_time': schedule_time
            }
            
        except Exception as e:
            logger.error(f"End-to-end workflow failed: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }

async def main():
    """Main function for running the AI Content Creator."""
    creator = AIContentCreator()
    
    # Example usage
    try:
        # Analyze the website first
        await creator.analyze_website()
        
        # Generate and publish Instagram post
        result = await creator.create_and_publish_content(
            platform='instagram',
            content_type='post',
            topic='mindfulness meditation'
        )
        
        print(f"Content creation result: {result}")
        
    except Exception as e:
        logger.error(f"Main workflow failed: {str(e)}")

if __name__ == "__main__":
    asyncio.run(main())