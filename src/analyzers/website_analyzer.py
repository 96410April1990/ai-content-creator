"""
Website Analyzer for extracting brand voice and content themes
"""

import asyncio
import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from urllib.parse import urljoin, urlparse
import aiohttp
from bs4 import BeautifulSoup
import openai

from src.utils.config import Config
from src.utils.logger import setup_logger
from src.utils.helpers import clean_text, extract_key_themes

logger = setup_logger(__name__)

class WebsiteAnalyzer:
    """
    Analyzes website content to understand brand voice, themes, and content style.
    """
    
    def __init__(self, config: Config):
        """
        Initialize the website analyzer.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.openai_client = openai.AsyncOpenAI(api_key=config.get('OPENAI_API_KEY'))
        self.analysis_cache_file = 'data/website_analysis_cache.json'
        self.cache_duration_hours = 24
        
        # Ensure data directory exists
        os.makedirs('data', exist_ok=True)
    
    async def analyze(self, website_url: str) -> Dict[str, Any]:
        """
        Perform comprehensive website analysis.
        
        Args:
            website_url: URL of the website to analyze
            
        Returns:
            Analysis results dictionary
        """
        logger.info(f"Starting comprehensive analysis of {website_url}")
        
        try:
            # Check cache first
            cached_analysis = await self._get_cached_analysis(website_url)
            if cached_analysis:
                logger.info("Using cached website analysis")
                return cached_analysis
            
            # Scrape website content
            scraped_data = await self._scrape_website(website_url)
            
            # Analyze content with AI
            ai_analysis = await self._analyze_with_ai(scraped_data)
            
            # Combine results
            full_analysis = {
                'website_url': website_url,
                'analysis_date': datetime.now().isoformat(),
                'scraped_data': scraped_data,
                'ai_analysis': ai_analysis,
                'content_themes': self._extract_content_themes(scraped_data),
                'brand_voice': ai_analysis.get('brand_voice', {}),
                'content_pillars': ai_analysis.get('content_pillars', []),
                'target_audience': ai_analysis.get('target_audience', {}),
                'recommendations': ai_analysis.get('recommendations', {})
            }
            
            # Cache the results
            await self._cache_analysis(website_url, full_analysis)
            
            logger.info("Website analysis completed successfully")
            return full_analysis
            
        except Exception as e:
            logger.error(f"Website analysis failed: {str(e)}")
            raise
    
    async def _scrape_website(self, website_url: str) -> Dict[str, Any]:
        """
        Scrape website content including pages, blog posts, and metadata.
        
        Args:
            website_url: Website URL to scrape
            
        Returns:
            Scraped data dictionary
        """
        logger.info(f"Scraping website content from {website_url}")
        
        scraped_data = {
            'homepage': {},
            'pages': [],
            'blog_posts': [],
            'navigation': [],
            'metadata': {}
        }
        
        async with aiohttp.ClientSession() as session:
            try:
                # Scrape homepage
                scraped_data['homepage'] = await self._scrape_page(session, website_url)
                
                # Find and scrape additional pages
                links = scraped_data['homepage'].get('internal_links', [])
                
                # Limit to first 10 pages to avoid overwhelming
                for link in links[:10]:
                    try:
                        page_data = await self._scrape_page(session, link)
                        if self._is_blog_post(page_data):
                            scraped_data['blog_posts'].append(page_data)
                        else:
                            scraped_data['pages'].append(page_data)
                    except Exception as e:
                        logger.warning(f"Failed to scrape page {link}: {str(e)}")
                        continue
                
                # Extract navigation structure
                scraped_data['navigation'] = self._extract_navigation(scraped_data['homepage'])
                
                # Extract metadata
                scraped_data['metadata'] = self._extract_site_metadata(scraped_data)
                
            except Exception as e:
                logger.error(f"Website scraping failed: {str(e)}")
                raise
        
        logger.info(f"Successfully scraped {len(scraped_data['pages'])} pages and {len(scraped_data['blog_posts'])} blog posts")
        return scraped_data
    
    async def _scrape_page(self, session: aiohttp.ClientSession, url: str) -> Dict[str, Any]:
        """
        Scrape a single page.
        
        Args:
            session: HTTP session
            url: Page URL
            
        Returns:
            Page data dictionary
        """
        try:
            async with session.get(url, timeout=30) as response:
                html = await response.text()
                soup = BeautifulSoup(html, 'html.parser')
                
                # Extract page content
                page_data = {
                    'url': url,
                    'title': self._extract_title(soup),
                    'description': self._extract_description(soup),
                    'content': self._extract_main_content(soup),
                    'headings': self._extract_headings(soup),
                    'images': self._extract_images(soup, url),
                    'internal_links': self._extract_internal_links(soup, url),
                    'keywords': self._extract_keywords(soup),
                    'word_count': 0
                }
                
                # Calculate word count
                if page_data['content']:
                    page_data['word_count'] = len(page_data['content'].split())
                
                return page_data
                
        except Exception as e:
            logger.error(f"Failed to scrape page {url}: {str(e)}")
            return {'url': url, 'error': str(e)}
    
    def _extract_title(self, soup: BeautifulSoup) -> str:
        """Extract page title."""
        title_tag = soup.find('title')
        return clean_text(title_tag.text) if title_tag else ""
    
    def _extract_description(self, soup: BeautifulSoup) -> str:
        """Extract meta description."""
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        if meta_desc:
            return clean_text(meta_desc.get('content', ''))
        
        # Fallback to OG description
        og_desc = soup.find('meta', attrs={'property': 'og:description'})
        if og_desc:
            return clean_text(og_desc.get('content', ''))
        
        return ""
    
    def _extract_main_content(self, soup: BeautifulSoup) -> str:
        """Extract main content from page."""
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Try to find main content areas
        main_content = ""
        
        # Look for main content selectors
        content_selectors = [
            'main', 'article', '.content', '.post-content', 
            '.entry-content', '#content', '.page-content'
        ]
        
        for selector in content_selectors:
            content_elem = soup.select_one(selector)
            if content_elem:
                main_content = clean_text(content_elem.get_text())
                break
        
        # Fallback to body content
        if not main_content:
            body = soup.find('body')
            if body:
                main_content = clean_text(body.get_text())
        
        return main_content[:5000]  # Limit to prevent overwhelming AI
    
    def _extract_headings(self, soup: BeautifulSoup) -> List[str]:
        """Extract all headings from page."""
        headings = []
        for heading_tag in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6']):
            heading_text = clean_text(heading_tag.get_text())
            if heading_text:
                headings.append(heading_text)
        return headings
    
    def _extract_images(self, soup: BeautifulSoup, base_url: str) -> List[Dict[str, str]]:
        """Extract images with alt text."""
        images = []
        for img in soup.find_all('img')[:10]:  # Limit to first 10 images
            src = img.get('src', '')
            alt = img.get('alt', '')
            
            if src:
                # Convert relative URLs to absolute
                if src.startswith('/'):
                    src = urljoin(base_url, src)
                
                images.append({
                    'src': src,
                    'alt': clean_text(alt),
                    'title': clean_text(img.get('title', ''))
                })
        
        return images
    
    def _extract_internal_links(self, soup: BeautifulSoup, base_url: str) -> List[str]:
        """Extract internal links from page."""
        base_domain = urlparse(base_url).netloc
        internal_links = []
        
        for link in soup.find_all('a', href=True):
            href = link['href']
            
            # Convert relative URLs to absolute
            if href.startswith('/'):
                href = urljoin(base_url, href)
            
            # Check if it's an internal link
            if urlparse(href).netloc == base_domain:
                if href not in internal_links:
                    internal_links.append(href)
        
        return internal_links[:20]  # Limit to prevent too many requests
    
    def _extract_keywords(self, soup: BeautifulSoup) -> List[str]:
        """Extract meta keywords."""
        keywords_meta = soup.find('meta', attrs={'name': 'keywords'})
        if keywords_meta:
            keywords_content = keywords_meta.get('content', '')
            return [kw.strip() for kw in keywords_content.split(',') if kw.strip()]
        return []
    
    def _extract_navigation(self, homepage_data: Dict) -> List[str]:
        """Extract navigation structure."""
        # This is a simplified extraction - in reality, you'd parse nav elements
        return homepage_data.get('internal_links', [])[:10]
    
    def _extract_site_metadata(self, scraped_data: Dict) -> Dict[str, Any]:
        """Extract overall site metadata."""
        all_content = ""
        total_pages = len(scraped_data['pages']) + len(scraped_data['blog_posts']) + 1
        
        # Combine all content for analysis
        if scraped_data['homepage'].get('content'):
            all_content += scraped_data['homepage']['content'] + " "
        
        for page in scraped_data['pages']:
            if page.get('content'):
                all_content += page['content'] + " "
        
        for post in scraped_data['blog_posts']:
            if post.get('content'):
                all_content += post['content'] + " "
        
        return {
            'total_pages': total_pages,
            'total_word_count': len(all_content.split()),
            'primary_themes': extract_key_themes(all_content),
            'site_title': scraped_data['homepage'].get('title', ''),
            'site_description': scraped_data['homepage'].get('description', '')
        }
    
    def _is_blog_post(self, page_data: Dict) -> bool:
        """Determine if a page is a blog post."""
        url = page_data.get('url', '').lower()
        title = page_data.get('title', '').lower()
        
        blog_indicators = ['blog', 'post', 'article', 'news']
        return any(indicator in url or indicator in title for indicator in blog_indicators)
    
    def _extract_content_themes(self, scraped_data: Dict) -> List[str]:
        """Extract content themes from scraped data."""
        all_text = ""
        
        # Combine all content
        if scraped_data['homepage'].get('content'):
            all_text += scraped_data['homepage']['content'] + " "
        
        for page in scraped_data['pages']:
            if page.get('content'):
                all_text += page['content'] + " "
        
        for post in scraped_data['blog_posts']:
            if post.get('content'):
                all_text += post['content'] + " "
        
        return extract_key_themes(all_text)
    
    async def _analyze_with_ai(self, scraped_data: Dict) -> Dict[str, Any]:
        """
        Use AI to analyze the scraped content for brand voice and strategy.
        
        Args:
            scraped_data: Scraped website data
            
        Returns:
            AI analysis results
        """
        logger.info("Analyzing content with AI")
        
        # Prepare content for AI analysis
        content_summary = self._prepare_content_for_ai(scraped_data)
        
        prompt = f"""
        Analyze the following website content for a mindfulness and traditional Indian fitness (vyayam) business:

        {content_summary}

        Please provide a comprehensive analysis including:

        1. Brand Voice Analysis:
           - Tone (professional, casual, inspirational, etc.)
           - Writing style characteristics
           - Key messaging themes
           - Personality traits

        2. Content Pillars (main topics/themes):
           - List 5-7 core content pillars
           - Brief description of each pillar

        3. Target Audience:
           - Primary demographics
           - Interests and pain points
           - Motivations and goals

        4. Content Strategy Recommendations:
           - Best content types for this audience
           - Optimal posting frequency
           - Engagement strategies
           - Content formats that would work best

        Please provide your response in JSON format.
        """
        
        try:
            response = await self.openai_client.chat.completions.create(
                model=self.config.get('OPENAI_MODEL'),
                messages=[
                    {"role": "system", "content": "You are an expert content strategist specializing in wellness, mindfulness, and fitness brands. Provide detailed, actionable analysis in JSON format."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3
            )
            
            # Parse the JSON response
            ai_analysis = json.loads(response.choices[0].message.content)
            
            logger.info("AI analysis completed successfully")
            return ai_analysis
            
        except Exception as e:
            logger.error(f"AI analysis failed: {str(e)}")
            # Return default analysis structure
            return {
                'brand_voice': {
                    'tone': 'inspirational',
                    'style': 'authentic and grounded'
                },
                'content_pillars': ['mindfulness', 'traditional fitness', 'wellness'],
                'target_audience': {
                    'primary': 'wellness-focused individuals',
                    'interests': ['fitness', 'mindfulness', 'traditional practices']
                },
                'recommendations': {
                    'content_types': ['educational posts', 'inspiration', 'tutorials']
                }
            }
    
    def _prepare_content_for_ai(self, scraped_data: Dict) -> str:
        """
        Prepare scraped content for AI analysis.
        
        Args:
            scraped_data: Scraped website data
            
        Returns:
            Formatted content string
        """
        content_parts = []
        
        # Add homepage content
        if scraped_data['homepage'].get('title'):
            content_parts.append(f"Site Title: {scraped_data['homepage']['title']}")
        
        if scraped_data['homepage'].get('description'):
            content_parts.append(f"Site Description: {scraped_data['homepage']['description']}")
        
        if scraped_data['homepage'].get('content'):
            content_parts.append(f"Homepage Content: {scraped_data['homepage']['content'][:1000]}")
        
        # Add sample page content
        for i, page in enumerate(scraped_data['pages'][:3]):  # Limit to 3 pages
            if page.get('content'):
                content_parts.append(f"Page {i+1} Content: {page['content'][:800]}")
        
        # Add sample blog posts
        for i, post in enumerate(scraped_data['blog_posts'][:3]):  # Limit to 3 posts
            if post.get('content'):
                content_parts.append(f"Blog Post {i+1}: {post['content'][:800]}")
        
        # Add navigation and themes
        if scraped_data.get('metadata', {}).get('primary_themes'):
            content_parts.append(f"Detected Themes: {', '.join(scraped_data['metadata']['primary_themes'])}")
        
        return '\n\n'.join(content_parts)
    
    async def _get_cached_analysis(self, website_url: str) -> Optional[Dict[str, Any]]:
        """
        Get cached analysis if available and not expired.
        
        Args:
            website_url: Website URL
            
        Returns:
            Cached analysis or None
        """
        if not os.path.exists(self.analysis_cache_file):
            return None
        
        try:
            with open(self.analysis_cache_file, 'r') as f:
                cache_data = json.load(f)
            
            if website_url in cache_data:
                cached_item = cache_data[website_url]
                cached_time = datetime.fromisoformat(cached_item['analysis_date'])
                
                # Check if cache is still valid
                if datetime.now() - cached_time < timedelta(hours=self.cache_duration_hours):
                    return cached_item
            
        except Exception as e:
            logger.warning(f"Failed to load cache: {str(e)}")
        
        return None
    
    async def _cache_analysis(self, website_url: str, analysis: Dict[str, Any]) -> None:
        """
        Cache analysis results.
        
        Args:
            website_url: Website URL
            analysis: Analysis results to cache
        """
        try:
            cache_data = {}
            
            # Load existing cache
            if os.path.exists(self.analysis_cache_file):
                with open(self.analysis_cache_file, 'r') as f:
                    cache_data = json.load(f)
            
            # Add new analysis
            cache_data[website_url] = analysis
            
            # Save cache
            with open(self.analysis_cache_file, 'w') as f:
                json.dump(cache_data, f, indent=2)
            
            logger.info(f"Analysis cached for {website_url}")
            
        except Exception as e:
            logger.warning(f"Failed to cache analysis: {str(e)}")
    
    async def get_cached_analysis(self) -> Optional[Dict[str, Any]]:
        """
        Get the most recent cached analysis.
        
        Returns:
            Most recent analysis or None
        """
        website_url = self.config.get('WEBSITE_URL')
        if website_url:
            return await self._get_cached_analysis(website_url)
        return None