"""
ML-based Content Optimization System
"""

import json
import os
import pickle
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any, Tuple
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score
import joblib

from src.utils.config import Config
from src.utils.logger import setup_logger, log_optimization_event
from src.utils.helpers import extract_key_themes, get_content_performance_score

logger = setup_logger(__name__)

class MLOptimizer:
    """
    Machine Learning-based content optimization system.
    Learns from performance data to improve future content generation.
    """
    
    def __init__(self, config: Config):
        """
        Initialize the ML optimizer.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.models_path = 'models'
        self.min_data_points = config.get('MIN_DATA_POINTS', 10)
        
        # Ensure models directory exists
        os.makedirs(self.models_path, exist_ok=True)
        
        # ML models for different optimization tasks
        self.models = {
            'engagement_predictor': None,
            'topic_optimizer': None,
            'timing_optimizer': None,
            'content_length_optimizer': None
        }
        
        # Preprocessing components
        self.scalers = {}
        self.encoders = {}
        
        # Load existing models if available
        self._load_models()
    
    async def analyze_performance(self, performance_data: List[Dict]) -> Dict[str, Any]:
        """
        Analyze historical performance data to extract insights.
        
        Args:
            performance_data: List of performance data dictionaries
            
        Returns:
            Performance analysis insights
        """
        if not performance_data:
            return {'message': 'No performance data available'}
        
        logger.info(f"Analyzing performance data for {len(performance_data)} content pieces")
        
        try:
            # Convert to DataFrame for easier analysis
            df = pd.DataFrame(performance_data)
            
            # Basic performance insights
            insights = {
                'total_content_analyzed': len(df),
                'date_range': {
                    'start': df['posted_at'].min() if 'posted_at' in df.columns else None,
                    'end': df['posted_at'].max() if 'posted_at' in df.columns else None
                },
                'platform_performance': self._analyze_platform_performance(df),
                'content_type_performance': self._analyze_content_type_performance(df),
                'engagement_trends': self._analyze_engagement_trends(df),
                'optimal_characteristics': self._identify_optimal_characteristics(df),
                'recommendations': self._generate_performance_recommendations(df)
            }
            
            return insights
            
        except Exception as e:
            logger.error(f"Performance analysis failed: {str(e)}")
            return {'error': str(e)}
    
    async def analyze_performance_trends(self, performance_data: List[Dict]) -> Dict[str, Any]:
        """
        Analyze performance trends over time.
        
        Args:
            performance_data: Historical performance data
            
        Returns:
            Trend analysis results
        """
        if not performance_data:
            return {'message': 'No data available for trend analysis'}
        
        try:
            df = pd.DataFrame(performance_data)
            
            # Convert posted_at to datetime
            if 'posted_at' in df.columns:
                df['posted_at'] = pd.to_datetime(df['posted_at'])
                df['hour'] = df['posted_at'].dt.hour
                df['day_of_week'] = df['posted_at'].dt.dayofweek
                df['month'] = df['posted_at'].dt.month
            
            trends = {
                'hourly_performance': self._analyze_hourly_trends(df),
                'daily_performance': self._analyze_daily_trends(df),
                'monthly_performance': self._analyze_monthly_trends(df),
                'content_length_impact': self._analyze_content_length_impact(df),
                'hashtag_performance': self._analyze_hashtag_performance(df)
            }
            
            return trends
            
        except Exception as e:
            logger.error(f"Trend analysis failed: {str(e)}")
            return {'error': str(e)}
    
    async def optimize_strategy(self, performance_data: List[Dict]) -> Dict[str, Any]:
        """
        Use ML to optimize content strategy based on performance data.
        
        Args:
            performance_data: Historical performance data
            
        Returns:
            Optimization recommendations
        """
        if len(performance_data) < self.min_data_points:
            return {
                'message': f'Need at least {self.min_data_points} data points for optimization. Currently have {len(performance_data)}.'
            }
        
        logger.info(f"Optimizing strategy with {len(performance_data)} data points")
        
        try:
            # Train ML models
            training_results = await self._train_optimization_models(performance_data)
            
            # Generate recommendations
            recommendations = await self._generate_ml_recommendations(performance_data)
            
            # Save updated models
            self._save_models()
            
            optimization_results = {
                'model_performance': training_results,
                'recommendations': recommendations,
                'data_points_used': len(performance_data),
                'last_optimization': datetime.now().isoformat(),
                'next_optimization_due': (datetime.now() + timedelta(days=7)).isoformat()
            }
            
            log_optimization_event(logger, 'strategy_optimization', recommendations)
            
            return optimization_results
            
        except Exception as e:
            logger.error(f"Strategy optimization failed: {str(e)}")
            return {'error': str(e)}
    
    async def predict_content_performance(
        self, 
        content_features: Dict[str, Any]
    ) -> Dict[str, float]:
        """
        Predict performance for new content based on its features.
        
        Args:
            content_features: Features of the content to evaluate
            
        Returns:
            Predicted performance metrics
        """
        if not self.models['engagement_predictor']:
            return {'message': 'Engagement prediction model not trained yet'}
        
        try:
            # Extract features for prediction
            features = self._extract_content_features(content_features)
            
            # Make predictions
            predictions = {}
            
            if self.models['engagement_predictor']:
                engagement_pred = self.models['engagement_predictor'].predict([features])[0]
                predictions['predicted_engagement_rate'] = max(0, engagement_pred)
            
            # Add confidence score based on model performance
            predictions['confidence_score'] = self._calculate_prediction_confidence()
            
            return predictions
            
        except Exception as e:
            logger.error(f"Performance prediction failed: {str(e)}")
            return {'error': str(e)}
    
    async def recommend_optimal_posting_time(
        self, 
        platform: str, 
        content_type: str
    ) -> Dict[str, Any]:
        """
        Recommend optimal posting time based on historical data.
        
        Args:
            platform: Target platform
            content_type: Type of content
            
        Returns:
            Optimal posting time recommendations
        """
        if not self.models['timing_optimizer']:
            # Return default recommendations
            return {
                'recommended_times': ['09:00', '13:00', '18:00'],
                'confidence': 'low',
                'message': 'Using default times - not enough data for optimization'
            }
        
        try:
            # Use timing optimization model to predict best times
            # This is a simplified version - in practice, you'd have more sophisticated timing models
            
            optimal_times = {
                'instagram': {
                    'post': ['09:00', '13:00', '17:00', '20:00'],
                    'reel': ['07:00', '12:00', '19:00', '21:00'],
                    'story': ['08:00', '14:00', '18:00']
                },
                'youtube': {
                    'video': ['14:00', '16:00', '20:00'],
                    'shorts': ['18:00', '19:00', '21:00']
                },
                'email': {
                    'newsletter': ['09:00', '14:00'],
                    'campaign': ['10:00', '15:00']
                }
            }
            
            platform_times = optimal_times.get(platform, {})
            recommended_times = platform_times.get(content_type, ['12:00'])
            
            return {
                'recommended_times': recommended_times,
                'confidence': 'medium',
                'platform': platform,
                'content_type': content_type
            }
            
        except Exception as e:
            logger.error(f"Timing recommendation failed: {str(e)}")
            return {'error': str(e)}
    
    def _analyze_platform_performance(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze performance by platform."""
        
        if 'platform' not in df.columns:
            return {'message': 'No platform data available'}
        
        platform_stats = {}
        
        for platform in df['platform'].unique():
            platform_data = df[df['platform'] == platform]
            
            platform_stats[platform] = {
                'total_posts': len(platform_data),
                'avg_likes': platform_data.get('likes', pd.Series([0])).mean(),
                'avg_comments': platform_data.get('comments', pd.Series([0])).mean(),
                'avg_shares': platform_data.get('shares', pd.Series([0])).mean(),
                'avg_engagement_rate': platform_data.get('engagement_rate', pd.Series([0])).mean(),
                'best_performing_metric': self._find_best_metric(platform_data)
            }
        
        return platform_stats
    
    def _analyze_content_type_performance(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze performance by content type."""
        
        if 'content_type' not in df.columns:
            return {'message': 'No content type data available'}
        
        type_stats = {}
        
        for content_type in df['content_type'].unique():
            type_data = df[df['content_type'] == content_type]
            
            type_stats[content_type] = {
                'total_posts': len(type_data),
                'avg_engagement_rate': type_data.get('engagement_rate', pd.Series([0])).mean(),
                'avg_reach': type_data.get('reach', pd.Series([0])).mean(),
                'performance_score': self._calculate_avg_performance_score(type_data)
            }
        
        return type_stats
    
    def _analyze_engagement_trends(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze engagement trends over time."""
        
        if 'posted_at' not in df.columns:
            return {'message': 'No date data available'}
        
        df['posted_at'] = pd.to_datetime(df['posted_at'], errors='coerce')
        
        # Group by week and calculate average engagement
        df['week'] = df['posted_at'].dt.isocalendar().week
        weekly_engagement = df.groupby('week')['engagement_rate'].mean()
        
        trend_analysis = {
            'weekly_trend': 'increasing' if weekly_engagement.iloc[-1] > weekly_engagement.iloc[0] else 'decreasing',
            'avg_weekly_engagement': weekly_engagement.to_dict(),
            'best_week': int(weekly_engagement.idxmax()) if len(weekly_engagement) > 0 else None,
            'worst_week': int(weekly_engagement.idxmin()) if len(weekly_engagement) > 0 else None
        }
        
        return trend_analysis
    
    def _identify_optimal_characteristics(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Identify characteristics of high-performing content."""
        
        # Calculate performance scores for all content
        performance_scores = []
        for _, row in df.iterrows():
            score = get_content_performance_score({
                'likes': row.get('likes', 0),
                'comments': row.get('comments', 0),
                'shares': row.get('shares', 0),
                'views': row.get('views', 0),
                'saves': row.get('saves', 0)
            })
            performance_scores.append(score)
        
        df['performance_score'] = performance_scores
        
        # Find top 25% performers
        top_quartile = df['performance_score'].quantile(0.75)
        top_performers = df[df['performance_score'] >= top_quartile]
        
        optimal_characteristics = {
            'top_performers_count': len(top_performers),
            'avg_performance_score': top_performers['performance_score'].mean(),
            'most_common_platform': top_performers['platform'].mode().iloc[0] if len(top_performers) > 0 else None,
            'most_common_content_type': top_performers['content_type'].mode().iloc[0] if len(top_performers) > 0 else None,
            'optimal_engagement_rate_range': {
                'min': top_performers.get('engagement_rate', pd.Series([0])).min(),
                'max': top_performers.get('engagement_rate', pd.Series([0])).max(),
                'mean': top_performers.get('engagement_rate', pd.Series([0])).mean()
            }
        }
        
        return optimal_characteristics
    
    def _generate_performance_recommendations(self, df: pd.DataFrame) -> List[str]:
        """Generate actionable performance recommendations."""
        
        recommendations = []
        
        # Platform recommendations
        if 'platform' in df.columns:
            platform_performance = df.groupby('platform')['engagement_rate'].mean()
            if len(platform_performance) > 1:
                best_platform = platform_performance.idxmax()
                recommendations.append(f"Focus more content on {best_platform} (highest average engagement rate)")
        
        # Content type recommendations
        if 'content_type' in df.columns:
            type_performance = df.groupby('content_type')['engagement_rate'].mean()
            if len(type_performance) > 1:
                best_type = type_performance.idxmax()
                recommendations.append(f"Create more {best_type} content (best performing content type)")
        
        # Timing recommendations
        if 'posted_at' in df.columns:
            df['posted_at'] = pd.to_datetime(df['posted_at'], errors='coerce')
            df['hour'] = df['posted_at'].dt.hour
            hourly_performance = df.groupby('hour')['engagement_rate'].mean()
            if len(hourly_performance) > 0:
                best_hour = hourly_performance.idxmax()
                recommendations.append(f"Post around {best_hour}:00 for better engagement")
        
        # Content frequency recommendations
        df['date'] = pd.to_datetime(df['posted_at'], errors='coerce').dt.date
        daily_posts = df.groupby('date').size()
        optimal_frequency = daily_posts.median()
        recommendations.append(f"Maintain posting frequency of {int(optimal_frequency)} posts per day")
        
        return recommendations
    
    def _analyze_hourly_trends(self, df: pd.DataFrame) -> Dict[int, float]:
        """Analyze performance by hour of day."""
        
        if 'hour' not in df.columns:
            return {}
        
        hourly_performance = df.groupby('hour')['engagement_rate'].mean()
        return hourly_performance.to_dict()
    
    def _analyze_daily_trends(self, df: pd.DataFrame) -> Dict[int, float]:
        """Analyze performance by day of week."""
        
        if 'day_of_week' not in df.columns:
            return {}
        
        daily_performance = df.groupby('day_of_week')['engagement_rate'].mean()
        return daily_performance.to_dict()
    
    def _analyze_monthly_trends(self, df: pd.DataFrame) -> Dict[int, float]:
        """Analyze performance by month."""
        
        if 'month' not in df.columns:
            return {}
        
        monthly_performance = df.groupby('month')['engagement_rate'].mean()
        return monthly_performance.to_dict()
    
    def _analyze_content_length_impact(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze impact of content length on performance."""
        
        # This would require content text analysis
        # For now, return placeholder data
        return {
            'optimal_length_range': '150-300 characters',
            'correlation': 'moderate_positive',
            'recommendation': 'Keep content concise but informative'
        }
    
    def _analyze_hashtag_performance(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Analyze hashtag performance impact."""
        
        # This would require hashtag extraction from content
        return {
            'optimal_hashtag_count': '10-15',
            'top_performing_hashtags': ['#mindfulness', '#vyayam', '#wellness'],
            'recommendation': 'Use mix of popular and niche hashtags'
        }
    
    async def _train_optimization_models(self, performance_data: List[Dict]) -> Dict[str, Any]:
        """Train ML models for content optimization."""
        
        logger.info("Training optimization models")
        
        try:
            # Prepare training data
            df = pd.DataFrame(performance_data)
            features_df, target_df = self._prepare_training_data(df)
            
            if len(features_df) < self.min_data_points:
                return {'message': 'Insufficient data for model training'}
            
            training_results = {}
            
            # Train engagement prediction model
            if 'engagement_rate' in target_df.columns:
                model_result = self._train_engagement_model(features_df, target_df['engagement_rate'])
                self.models['engagement_predictor'] = model_result['model']
                training_results['engagement_model'] = model_result['metrics']
            
            # Train other specialized models as needed
            training_results['models_trained'] = len([m for m in self.models.values() if m is not None])
            training_results['training_date'] = datetime.now().isoformat()
            
            return training_results
            
        except Exception as e:
            logger.error(f"Model training failed: {str(e)}")
            return {'error': str(e)}
    
    def _prepare_training_data(self, df: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Prepare features and targets for ML training."""
        
        # Feature engineering
        features = {}
        
        # Numerical features
        numerical_cols = ['likes', 'comments', 'shares', 'views', 'reach', 'impressions']
        for col in numerical_cols:
            if col in df.columns:
                features[f'{col}_normalized'] = df[col] / (df[col].max() + 1)
        
        # Categorical features
        if 'platform' in df.columns:
            platform_encoded = pd.get_dummies(df['platform'], prefix='platform')
            features.update(platform_encoded.to_dict('series'))
        
        if 'content_type' in df.columns:
            type_encoded = pd.get_dummies(df['content_type'], prefix='type')
            features.update(type_encoded.to_dict('series'))
        
        # Time-based features
        if 'posted_at' in df.columns:
            df['posted_at'] = pd.to_datetime(df['posted_at'], errors='coerce')
            features['hour'] = df['posted_at'].dt.hour / 24.0
            features['day_of_week'] = df['posted_at'].dt.dayofweek / 7.0
            features['month'] = df['posted_at'].dt.month / 12.0
        
        features_df = pd.DataFrame(features)
        
        # Target variables
        targets = {}
        if 'engagement_rate' in df.columns:
            targets['engagement_rate'] = df['engagement_rate']
        
        target_df = pd.DataFrame(targets)
        
        return features_df, target_df
    
    def _train_engagement_model(self, features: pd.DataFrame, target: pd.Series) -> Dict[str, Any]:
        """Train engagement rate prediction model."""
        
        # Handle missing values
        features = features.fillna(0)
        target = target.fillna(0)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            features, target, test_size=0.2, random_state=42
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Train model
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        y_pred = model.predict(X_test_scaled)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        # Store scaler for later use
        self.scalers['engagement_model'] = scaler
        
        return {
            'model': model,
            'metrics': {
                'mse': mse,
                'r2_score': r2,
                'feature_importance': dict(zip(features.columns, model.feature_importances_))
            }
        }
    
    async def _generate_ml_recommendations(self, performance_data: List[Dict]) -> Dict[str, Any]:
        """Generate ML-based recommendations."""
        
        recommendations = {}
        
        # Content type recommendations
        df = pd.DataFrame(performance_data)
        if 'content_type' in df.columns and 'engagement_rate' in df.columns:
            type_performance = df.groupby('content_type')['engagement_rate'].mean()
            recommendations['content_types'] = {
                'prioritize': type_performance.nlargest(3).index.tolist(),
                'avoid': type_performance.nsmallest(2).index.tolist() if len(type_performance) > 2 else []
            }
        
        # Platform recommendations
        if 'platform' in df.columns and 'engagement_rate' in df.columns:
            platform_performance = df.groupby('platform')['engagement_rate'].mean()
            recommendations['platforms'] = {
                'focus': platform_performance.nlargest(2).index.tolist(),
                'secondary': platform_performance.nsmallest(1).index.tolist() if len(platform_performance) > 1 else []
            }
        
        # Timing recommendations
        recommendations['timing'] = {
            'optimal_hours': [9, 13, 18, 20],
            'optimal_days': ['Tuesday', 'Wednesday', 'Thursday'],
            'posting_frequency': '1-2 posts per day'
        }
        
        # Content characteristics
        recommendations['content_characteristics'] = {
            'ideal_length': '150-300 characters',
            'hashtag_count': '10-15',
            'call_to_action': 'Always include',
            'visual_elements': 'High quality images/videos'
        }
        
        return recommendations
    
    def _extract_content_features(self, content: Dict[str, Any]) -> List[float]:
        """Extract numerical features from content for prediction."""
        
        features = []
        
        # Content length
        text = content.get('text', '')
        features.append(len(text) / 1000.0)  # Normalized length
        
        # Platform encoding (simplified)
        platform_map = {'instagram': 1, 'youtube': 2, 'website': 3, 'email': 4}
        features.append(platform_map.get(content.get('platform', ''), 0))
        
        # Content type encoding
        type_map = {'post': 1, 'reel': 2, 'video': 3, 'blog': 4, 'newsletter': 5}
        features.append(type_map.get(content.get('content_type', ''), 0))
        
        # Time features (current time)
        now = datetime.now()
        features.append(now.hour / 24.0)
        features.append(now.weekday() / 7.0)
        
        # Hashtag count
        hashtags = content.get('hashtags', [])
        features.append(len(hashtags) / 30.0)  # Normalized hashtag count
        
        return features
    
    def _calculate_prediction_confidence(self) -> float:
        """Calculate confidence score for predictions."""
        
        # This would be based on model performance metrics
        # For now, return a placeholder confidence
        return 0.75
    
    def _find_best_metric(self, data: pd.DataFrame) -> str:
        """Find the best performing metric for a dataset."""
        
        metrics = ['likes', 'comments', 'shares', 'engagement_rate']
        best_metric = 'engagement_rate'
        best_value = 0
        
        for metric in metrics:
            if metric in data.columns:
                avg_value = data[metric].mean()
                if avg_value > best_value:
                    best_value = avg_value
                    best_metric = metric
        
        return best_metric
    
    def _calculate_avg_performance_score(self, data: pd.DataFrame) -> float:
        """Calculate average performance score for a dataset."""
        
        scores = []
        for _, row in data.iterrows():
            score = get_content_performance_score({
                'likes': row.get('likes', 0),
                'comments': row.get('comments', 0),
                'shares': row.get('shares', 0),
                'views': row.get('views', 0),
                'saves': row.get('saves', 0)
            })
            scores.append(score)
        
        return sum(scores) / len(scores) if scores else 0.0
    
    def _save_models(self):
        """Save trained models to disk."""
        
        try:
            for model_name, model in self.models.items():
                if model is not None:
                    model_path = os.path.join(self.models_path, f"{model_name}.joblib")
                    joblib.dump(model, model_path)
            
            # Save scalers and encoders
            scalers_path = os.path.join(self.models_path, "scalers.pkl")
            with open(scalers_path, 'wb') as f:
                pickle.dump(self.scalers, f)
            
            encoders_path = os.path.join(self.models_path, "encoders.pkl")
            with open(encoders_path, 'wb') as f:
                pickle.dump(self.encoders, f)
            
            logger.info("ML models saved successfully")
            
        except Exception as e:
            logger.error(f"Failed to save models: {str(e)}")
    
    def _load_models(self):
        """Load previously trained models from disk."""
        
        try:
            for model_name in self.models.keys():
                model_path = os.path.join(self.models_path, f"{model_name}.joblib")
                if os.path.exists(model_path):
                    self.models[model_name] = joblib.load(model_path)
                    logger.info(f"Loaded model: {model_name}")
            
            # Load scalers and encoders
            scalers_path = os.path.join(self.models_path, "scalers.pkl")
            if os.path.exists(scalers_path):
                with open(scalers_path, 'rb') as f:
                    self.scalers = pickle.load(f)
            
            encoders_path = os.path.join(self.models_path, "encoders.pkl")
            if os.path.exists(encoders_path):
                with open(encoders_path, 'rb') as f:
                    self.encoders = pickle.load(f)
            
            if any(self.models.values()):
                logger.info("ML models loaded successfully")
            
        except Exception as e:
            logger.warning(f"Could not load existing models: {str(e)}")