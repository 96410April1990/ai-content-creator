#!/usr/bin/env python3
"""
Performance Analysis CLI Tool
Analyze content performance and generate reports
"""

import asyncio
import argparse
import json
import sys
import os
from datetime import datetime

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.analytics.performance_tracker import PerformanceTracker
from src.optimizers.ml_optimizer import MLOptimizer
from src.utils.config import Config

async def main():
    parser = argparse.ArgumentParser(description='Performance Analysis CLI')
    
    parser.add_argument('--days', 
                       type=int, 
                       default=30,
                       help='Number of days to analyze (default: 30)')
    
    parser.add_argument('--platform',
                       choices=['instagram', 'youtube', 'website', 'email'],
                       help='Analyze specific platform only')
    
    parser.add_argument('--update-metrics',
                       action='store_true',
                       help='Update all metrics before analysis')
    
    parser.add_argument('--top-performers',
                       type=int,
                       default=5,
                       help='Number of top performers to show (default: 5)')
    
    parser.add_argument('--optimize',
                       action='store_true',
                       help='Run ML optimization')
    
    parser.add_argument('--export',
                       help='Export results to JSON file')
    
    args = parser.parse_args()
    
    try:
        # Initialize components
        config = Config()
        tracker = PerformanceTracker(config)
        optimizer = MLOptimizer(config)
        
        print("📊 Performance Analysis Tool")
        print("="*50)
        
        # Update metrics if requested
        if args.update_metrics:
            print("🔄 Updating all metrics...")
            update_results = await tracker.update_all_metrics()
            print(f"✅ Updated: {update_results['success']} | Failed: {update_results['failed']} | Skipped: {update_results['skipped']}")
            print()
        
        # Get performance data
        print(f"📈 Analyzing performance for last {args.days} days...")
        performance_data = await tracker.get_performance_data(args.days)
        
        if not performance_data:
            print("❌ No performance data available")
            return 1
        
        print(f"✅ Found {len(performance_data)} content pieces")
        print()
        
        # Platform-specific analysis
        if args.platform:
            print(f"🎯 Platform Analysis: {args.platform.title()}")
            platform_summary = await tracker.get_platform_summary(args.platform, args.days)
            
            print(f"Total Posts: {platform_summary.get('total_posts', 0)}")
            print(f"Total Likes: {platform_summary.get('total_likes', 0):,}")
            print(f"Total Comments: {platform_summary.get('total_comments', 0):,}")
            print(f"Total Views: {platform_summary.get('total_views', 0):,}")
            print(f"Avg Engagement Rate: {platform_summary.get('avg_engagement_rate', 0):.2f}%")
            print()
        
        # Overall analysis
        print("🔍 Performance Analysis")
        analysis = await optimizer.analyze_performance(performance_data)
        
        if 'platform_performance' in analysis:
            print("\n📱 Platform Performance:")
            for platform, stats in analysis['platform_performance'].items():
                print(f"  {platform}: {stats.get('total_posts', 0)} posts, {stats.get('avg_engagement_rate', 0):.2f}% avg engagement")
        
        if 'content_type_performance' in analysis:
            print("\n📝 Content Type Performance:")
            for content_type, stats in analysis['content_type_performance'].items():
                print(f"  {content_type}: {stats.get('total_posts', 0)} posts, Score: {stats.get('performance_score', 0):.2f}")
        
        # Top performers
        print(f"\n🏆 Top {args.top_performers} Performers:")
        top_performers = await tracker.analyze_top_performers(args.platform, args.top_performers)
        
        for i, performer in enumerate(top_performers, 1):
            print(f"  {i}. {performer['content_id']} ({performer['platform']}) - Score: {performer.get('performance_score', 0):.2f}")
        
        # Recommendations
        if 'recommendations' in analysis:
            print("\n💡 Recommendations:")
            for rec in analysis['recommendations']:
                print(f"  • {rec}")
        
        # ML Optimization
        if args.optimize:
            print("\n🤖 Running ML Optimization...")
            optimization_results = await optimizer.optimize_strategy(performance_data)
            
            if 'recommendations' in optimization_results:
                print("\n🎯 ML-Based Recommendations:")
                ml_recs = optimization_results['recommendations']
                
                if 'content_types' in ml_recs:
                    prioritize = ml_recs['content_types'].get('prioritize', [])
                    if prioritize:
                        print(f"  • Focus on: {', '.join(prioritize)}")
                
                if 'platforms' in ml_recs:
                    focus = ml_recs['platforms'].get('focus', [])
                    if focus:
                        print(f"  • Best platforms: {', '.join(focus)}")
                
                if 'timing' in ml_recs:
                    timing = ml_recs['timing']
                    hours = timing.get('optimal_hours', [])
                    if hours:
                        print(f"  • Best posting times: {', '.join(map(str, hours))}:00")
        
        # Export results
        if args.export:
            export_data = {
                'analysis_date': datetime.now().isoformat(),
                'period_days': args.days,
                'platform_filter': args.platform,
                'total_content': len(performance_data),
                'analysis_results': analysis,
                'top_performers': top_performers
            }
            
            if args.optimize and 'optimization_results' in locals():
                export_data['optimization_results'] = optimization_results
            
            with open(args.export, 'w') as f:
                json.dump(export_data, f, indent=2, default=str)
            
            print(f"\n💾 Results exported to: {args.export}")
        
        print("\n✅ Analysis complete!")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = asyncio.run(main())