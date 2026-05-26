"""
Performance Analytics System for tracking content engagement and metrics
"""

import json
import os
import sqlite3
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
import pandas as pd
import aiohttp
from dataclasses import dataclass, asdict

from src.utils.config import Config
from src.utils.logger import setup_logger, log_performance_update
from src.utils.helpers import get_content_performance_score

logger = setup_logger(__name__)

@dataclass
class ContentMetrics:
    """Data class for content performance metrics."""
    content_id: str
    platform: str
    content_type: str
    posted_at: datetime
    likes: int = 0
    comments: int = 0
    shares: int = 0
    views: int = 0
    saves: int = 0
    reach: int = 0
    impressions: int = 0
    engagement_rate: float = 0.0
    click_through_rate: float = 0.0
    conversion_rate: float = 0.0
    watch_time: int = 0  # for videos, in seconds
    updated_at: datetime = None

class PerformanceTracker:
    """
    Tracks and analyzes content performance across platforms.
    """
    
    def __init__(self, config: Config):
        """
        Initialize the performance tracker.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.db_path = 'data/performance_metrics.db'
        self.analytics_cache = {}
        
        # Ensure data directory exists
        os.makedirs('data', exist_ok=True)
        
        # Initialize database
        self._init_database()
        
        # Platform trackers
        self.platform_trackers = {
            'instagram': InstagramTracker(config),
            'youtube': YouTubeTracker(config),
            'website': WebsiteTracker(config),
            'email': EmailTracker(config)
        }
    
    def _init_database(self):
        """Initialize SQLite database for storing performance metrics."""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create metrics table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS content_metrics (
                content_id TEXT PRIMARY KEY,
                platform TEXT NOT NULL,
                content_type TEXT NOT NULL,
                posted_at TEXT NOT NULL,
                likes INTEGER DEFAULT 0,
                comments INTEGER DEFAULT 0,
                shares INTEGER DEFAULT 0,
                views INTEGER DEFAULT 0,
                saves INTEGER DEFAULT 0,
                reach INTEGER DEFAULT 0,
                impressions INTEGER DEFAULT 0,
                engagement_rate REAL DEFAULT 0.0,
                click_through_rate REAL DEFAULT 0.0,
                conversion_rate REAL DEFAULT 0.0,
                watch_time INTEGER DEFAULT 0,
                updated_at TEXT,
                content_data TEXT
            )
        ''')
        
        # Create performance summary table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS performance_summary (
                date TEXT PRIMARY KEY,
                platform TEXT NOT NULL,
                total_posts INTEGER DEFAULT 0,
                avg_engagement_rate REAL DEFAULT 0.0,
                total_reach INTEGER DEFAULT 0,
                total_impressions INTEGER DEFAULT 0,
                best_performing_post TEXT,
                worst_performing_post TEXT,
                summary_data TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
        
        logger.info("Performance tracking database initialized")
    
    async def track_content(
        self,
        content: Dict[str, Any],
        platform: str,
        post_id: Optional[str] = None
    ) -> None:
        """
        Start tracking a new piece of content.
        
        Args:
            content: Content dictionary
            platform: Platform where content was posted
            post_id: Platform-specific post ID
        """
        try:
            content_id = content.get('id', f"{platform}_{datetime.now().timestamp()}")
            
            # Create initial metrics record
            metrics = ContentMetrics(
                content_id=content_id,
                platform=platform,
                content_type=content.get('content_type', 'unknown'),
                posted_at=datetime.now(),
                updated_at=datetime.now()
            )
            
            # Save to database
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT OR REPLACE INTO content_metrics 
                (content_id, platform, content_type, posted_at, updated_at, content_data)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                content_id, platform, metrics.content_type, 
                metrics.posted_at.isoformat(), metrics.updated_at.isoformat(),
                json.dumps(content)
            ))
            
            conn.commit()
            conn.close()
            
            logger.info(f"Started tracking content: {content_id} on {platform}")
            
        except Exception as e:
            logger.error(f"Failed to start content tracking: {str(e)}")
    
    async def update_metrics(self, content_id: str, platform: str) -> bool:
        """
        Update metrics for a specific piece of content.
        
        Args:
            content_id: Content identifier
            platform: Platform name
            
        Returns:
            Success status
        """
        if platform not in self.platform_trackers:
            logger.warning(f"No tracker available for platform: {platform}")
            return False
        
        try:
            tracker = self.platform_trackers[platform]
            metrics = await tracker.get_content_metrics(content_id)
            
            if metrics:
                await self._save_metrics(metrics)
                log_performance_update(logger, platform, asdict(metrics))
                return True
            
            return False
            
        except Exception as e:
            logger.error(f"Failed to update metrics for {content_id}: {str(e)}")
            return False
    
    async def _save_metrics(self, metrics: ContentMetrics) -> None:
        """Save metrics to database."""
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE content_metrics SET
                likes = ?, comments = ?, shares = ?, views = ?, saves = ?,
                reach = ?, impressions = ?, engagement_rate = ?,
                click_through_rate = ?, conversion_rate = ?, watch_time = ?,
                updated_at = ?
            WHERE content_id = ?
        ''', (
            metrics.likes, metrics.comments, metrics.shares, metrics.views, metrics.saves,
            metrics.reach, metrics.impressions, metrics.engagement_rate,
            metrics.click_through_rate, metrics.conversion_rate, metrics.watch_time,
            datetime.now().isoformat(), metrics.content_id
        ))
        
        conn.commit()
        conn.close()
    
    async def get_performance_data(self, days_back: int = 30) -> List[Dict[str, Any]]:
        """
        Get performance data for the specified time period.
        
        Args:
            days_back: Number of days to look back
            
        Returns:
            List of performance data dictionaries
        """
        try:
            cutoff_date = datetime.now() - timedelta(days=days_back)
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT * FROM content_metrics 
                WHERE posted_at >= ? 
                ORDER BY posted_at DESC
            ''', (cutoff_date.isoformat(),))
            
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            
            conn.close()
            
            # Convert to list of dictionaries
            performance_data = []
            for row in rows:
                data = dict(zip(columns, row))
                
                # Parse JSON content data if available
                if data.get('content_data'):
                    try:
                        data['content_data'] = json.loads(data['content_data'])
                    except json.JSONDecodeError:
                        pass
                
                performance_data.append(data)
            
            return performance_data
            
        except Exception as e:
            logger.error(f"Failed to get performance data: {str(e)}")
            return []
    
    async def get_all_performance_data(self) -> List[Dict[str, Any]]:
        """Get all historical performance data."""
        return await self.get_performance_data(days_back=365)
    
    async def analyze_top_performers(
        self, 
        platform: Optional[str] = None, 
        limit: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Analyze top-performing content.
        
        Args:
            platform: Specific platform to analyze (optional)
            limit: Number of top performers to return
            
        Returns:
            List of top-performing content
        """
        try:
            conn = sqlite3.connect(self.db_path)
            query = '''
                SELECT *, 
                (likes + comments * 2 + shares * 3 + saves * 2) as performance_score
                FROM content_metrics 
            '''
            
            params = []
            if platform:
                query += ' WHERE platform = ?'
                params.append(platform)
            
            query += ' ORDER BY performance_score DESC LIMIT ?'
            params.append(limit)
            
            cursor = conn.cursor()
            cursor.execute(query, params)
            
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            
            conn.close()
            
            top_performers = []
            for row in rows:
                data = dict(zip(columns, row))
                if data.get('content_data'):
                    try:
                        data['content_data'] = json.loads(data['content_data'])
                    except json.JSONDecodeError:
                        pass
                top_performers.append(data)
            
            return top_performers
            
        except Exception as e:
            logger.error(f"Failed to analyze top performers: {str(e)}")
            return []
    
    async def get_platform_summary(self, platform: str, days_back: int = 30) -> Dict[str, Any]:
        """
        Get performance summary for a specific platform.
        
        Args:
            platform: Platform to summarize
            days_back: Number of days to analyze
            
        Returns:
            Platform performance summary
        """
        try:
            performance_data = await self.get_performance_data(days_back)
            platform_data = [d for d in performance_data if d['platform'] == platform]
            
            if not platform_data:
                return {'platform': platform, 'message': 'No data available'}
            
            # Calculate summary statistics
            total_posts = len(platform_data)
            total_likes = sum(d.get('likes', 0) for d in platform_data)
            total_comments = sum(d.get('comments', 0) for d in platform_data)
            total_shares = sum(d.get('shares', 0) for d in platform_data)
            total_views = sum(d.get('views', 0) for d in platform_data)
            total_reach = sum(d.get('reach', 0) for d in platform_data)
            
            avg_engagement_rate = sum(d.get('engagement_rate', 0) for d in platform_data) / total_posts
            
            # Find best and worst performers
            scored_posts = []
            for post in platform_data:
                score = get_content_performance_score({
                    'likes': post.get('likes', 0),
                    'comments': post.get('comments', 0),
                    'shares': post.get('shares', 0),
                    'views': post.get('views', 0),
                    'saves': post.get('saves', 0)
                })
                scored_posts.append((post, score))
            
            scored_posts.sort(key=lambda x: x[1], reverse=True)
            
            best_post = scored_posts[0][0] if scored_posts else None
            worst_post = scored_posts[-1][0] if scored_posts else None
            
            return {
                'platform': platform,
                'period_days': days_back,
                'total_posts': total_posts,
                'total_likes': total_likes,
                'total_comments': total_comments,
                'total_shares': total_shares,
                'total_views': total_views,
                'total_reach': total_reach,
                'avg_engagement_rate': avg_engagement_rate,
                'best_performing_post': {
                    'content_id': best_post.get('content_id') if best_post else None,
                    'performance_score': scored_posts[0][1] if scored_posts else 0
                },
                'worst_performing_post': {
                    'content_id': worst_post.get('content_id') if worst_post else None,
                    'performance_score': scored_posts[-1][1] if scored_posts else 0
                }
            }
            
        except Exception as e:
            logger.error(f"Failed to get platform summary: {str(e)}")
            return {'platform': platform, 'error': str(e)}
    
    async def update_all_metrics(self) -> Dict[str, int]:
        """
        Update metrics for all tracked content across platforms.
        
        Returns:
            Summary of update results
        """
        logger.info("Starting bulk metrics update")
        
        results = {'success': 0, 'failed': 0, 'skipped': 0}
        
        try:
            # Get all content that needs updating (posted in last 30 days)
            recent_data = await self.get_performance_data(days_back=30)
            
            for content in recent_data:
                content_id = content['content_id']
                platform = content['platform']
                
                # Skip if updated recently (within 1 hour)
                if content.get('updated_at'):
                    last_update = datetime.fromisoformat(content['updated_at'])
                    if datetime.now() - last_update < timedelta(hours=1):
                        results['skipped'] += 1
                        continue
                
                # Update metrics
                success = await self.update_metrics(content_id, platform)
                if success:
                    results['success'] += 1
                else:
                    results['failed'] += 1
            
            logger.info(f"Bulk metrics update completed: {results}")
            return results
            
        except Exception as e:
            logger.error(f"Bulk metrics update failed: {str(e)}")
            return results


class InstagramTracker:
    """Instagram-specific metrics tracker."""
    
    def __init__(self, config: Config):
        self.config = config
        self.access_token = config.get('INSTAGRAM_ACCESS_TOKEN')
    
    async def get_content_metrics(self, content_id: str) -> Optional[ContentMetrics]:
        """Get Instagram content metrics."""
        
        # Instagram API integration would go here
        # For now, return mock data for demonstration
        logger.info(f"Fetching Instagram metrics for {content_id}")
        
        # Mock data - in real implementation, this would call Instagram API
        import random
        
        return ContentMetrics(
            content_id=content_id,
            platform='instagram',
            content_type='post',
            posted_at=datetime.now() - timedelta(days=1),
            likes=random.randint(50, 500),
            comments=random.randint(5, 50),
            shares=random.randint(1, 20),
            saves=random.randint(10, 100),
            reach=random.randint(200, 2000),
            impressions=random.randint(500, 5000),
            engagement_rate=random.uniform(2.0, 8.0),
            updated_at=datetime.now()
        )


class YouTubeTracker:
    """YouTube-specific metrics tracker."""
    
    def __init__(self, config: Config):
        self.config = config
        self.api_key = config.get('YOUTUBE_API_KEY')
    
    async def get_content_metrics(self, content_id: str) -> Optional[ContentMetrics]:
        """Get YouTube content metrics."""
        
        logger.info(f"Fetching YouTube metrics for {content_id}")
        
        # Mock data - in real implementation, this would call YouTube Analytics API
        import random
        
        return ContentMetrics(
            content_id=content_id,
            platform='youtube',
            content_type='video',
            posted_at=datetime.now() - timedelta(days=2),
            likes=random.randint(20, 200),
            comments=random.randint(2, 30),
            shares=random.randint(1, 15),
            views=random.randint(100, 5000),
            watch_time=random.randint(300, 1800),  # seconds
            click_through_rate=random.uniform(3.0, 12.0),
            updated_at=datetime.now()
        )


class WebsiteTracker:
    """Website/blog metrics tracker."""
    
    def __init__(self, config: Config):
        self.config = config
        self.ga_id = config.get('GOOGLE_ANALYTICS_ID')
    
    async def get_content_metrics(self, content_id: str) -> Optional[ContentMetrics]:
        """Get website content metrics."""
        
        logger.info(f"Fetching website metrics for {content_id}")
        
        # Mock data - in real implementation, this would call Google Analytics API
        import random
        
        return ContentMetrics(
            content_id=content_id,
            platform='website',
            content_type='blog',
            posted_at=datetime.now() - timedelta(days=3),
            views=random.randint(50, 1000),
            click_through_rate=random.uniform(1.0, 5.0),
            conversion_rate=random.uniform(0.5, 3.0),
            updated_at=datetime.now()
        )


class EmailTracker:
    """Email campaign metrics tracker."""
    
    def __init__(self, config: Config):
        self.config = config
    
    async def get_content_metrics(self, content_id: str) -> Optional[ContentMetrics]:
        """Get email campaign metrics."""
        
        logger.info(f"Fetching email metrics for {content_id}")
        
        # Mock data - in real implementation, this would call email service API
        import random
        
        return ContentMetrics(
            content_id=content_id,
            platform='email',
            content_type='newsletter',
            posted_at=datetime.now() - timedelta(days=1),
            views=random.randint(100, 1000),  # opens
            click_through_rate=random.uniform(2.0, 15.0),
            conversion_rate=random.uniform(0.5, 5.0),
            updated_at=datetime.now()
        )