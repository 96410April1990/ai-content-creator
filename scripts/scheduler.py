#!/usr/bin/env python3
"""
Scheduled Content Runner
Runs as a background service to process scheduled content and update metrics
"""

import asyncio
import schedule
import time
import logging
from datetime import datetime
import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.main import AIContentCreator
from src.utils.logger import setup_logger

logger = setup_logger(__name__, log_file='logs/scheduler.log')

class ContentScheduler:
    """Background service for scheduled content processing."""
    
    def __init__(self):
        self.creator = AIContentCreator()
        self.running = False
    
    async def process_scheduled_posts(self):
        """Process any scheduled posts that are due."""
        try:
            logger.info("Processing scheduled posts...")
            await self.creator.publisher.process_scheduled_posts()
            logger.info("Scheduled posts processing completed")
        except Exception as e:
            logger.error(f"Error processing scheduled posts: {str(e)}")
    
    async def update_performance_metrics(self):
        """Update performance metrics for recent content."""
        try:
            logger.info("Updating performance metrics...")
            results = await self.creator.performance_tracker.update_all_metrics()
            logger.info(f"Metrics updated - Success: {results['success']}, Failed: {results['failed']}")
        except Exception as e:
            logger.error(f"Error updating metrics: {str(e)}")
    
    async def run_weekly_optimization(self):
        """Run weekly ML optimization."""
        try:
            logger.info("Running weekly optimization...")
            performance_data = await self.creator.performance_tracker.get_all_performance_data()
            
            if len(performance_data) >= 10:  # Minimum data points
                optimization_results = await self.creator.optimizer.optimize_strategy(performance_data)
                logger.info(f"Weekly optimization completed: {optimization_results}")
            else:
                logger.info("Insufficient data for optimization")
                
        except Exception as e:
            logger.error(f"Error in weekly optimization: {str(e)}")
    
    async def analyze_website(self):
        """Re-analyze website for brand voice updates."""
        try:
            logger.info("Re-analyzing website...")
            await self.creator.analyze_website()
            logger.info("Website analysis completed")
        except Exception as e:
            logger.error(f"Error analyzing website: {str(e)}")
    
    def start(self):
        """Start the scheduler service."""
        logger.info("Starting Content Scheduler service...")
        
        # Schedule tasks
        schedule.every(5).minutes.do(lambda: asyncio.create_task(self.process_scheduled_posts()))
        schedule.every().hour.do(lambda: asyncio.create_task(self.update_performance_metrics()))
        schedule.every().sunday.at("02:00").do(lambda: asyncio.create_task(self.run_weekly_optimization()))
        schedule.every().monday.at("03:00").do(lambda: asyncio.create_task(self.analyze_website()))
        
        self.running = True
        logger.info("Scheduler service started")
        
        print("🤖 AI Content Creator Scheduler Started")
        print("📅 Schedule:")
        print("   • Process scheduled posts: Every 5 minutes")
        print("   • Update metrics: Every hour")
        print("   • ML optimization: Every Sunday at 2:00 AM")
        print("   • Website re-analysis: Every Monday at 3:00 AM")
        print("\n🔄 Service is running... Press Ctrl+C to stop")
        
        try:
            while self.running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            logger.info("Scheduler service stopped by user")
            print("\n👋 Scheduler service stopped")
            self.running = False

async def run_single_task(task_name: str):
    """Run a single scheduled task."""
    scheduler = ContentScheduler()
    
    tasks = {
        'process_posts': scheduler.process_scheduled_posts,
        'update_metrics': scheduler.update_performance_metrics,
        'optimize': scheduler.run_weekly_optimization,
        'analyze_website': scheduler.analyze_website
    }
    
    if task_name in tasks:
        print(f"🚀 Running task: {task_name}")
        await tasks[task_name]()
        print("✅ Task completed")
    else:
        print(f"❌ Unknown task: {task_name}")
        print(f"Available tasks: {', '.join(tasks.keys())}")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Content Scheduler Service')
    parser.add_argument('--task', 
                       choices=['process_posts', 'update_metrics', 'optimize', 'analyze_website'],
                       help='Run a single task instead of starting the service')
    parser.add_argument('--daemon', 
                       action='store_true',
                       help='Run as daemon (background service)')
    
    args = parser.parse_args()
    
    # Ensure logs directory exists
    os.makedirs('logs', exist_ok=True)
    
    if args.task:
        # Run single task
        asyncio.run(run_single_task(args.task))
    else:
        # Start scheduler service
        scheduler = ContentScheduler()
        
        if args.daemon:
            # Run as daemon
            import daemon
            with daemon.DaemonContext():
                scheduler.start()
        else:
            # Run in foreground
            scheduler.start()

if __name__ == "__main__":
    main()