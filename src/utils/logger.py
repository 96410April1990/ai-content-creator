"""
Logging utilities for AI Content Creator
"""

import logging
import sys
from datetime import datetime
from typing import Optional

def setup_logger(name: str, level: str = 'INFO', log_file: Optional[str] = None) -> logging.Logger:
    """
    Set up a logger with consistent formatting.
    
    Args:
        name: Logger name
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional log file path
        
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper()))
    
    # Avoid adding multiple handlers
    if logger.handlers:
        return logger
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (if specified)
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger

def log_content_generation(logger: logging.Logger, platform: str, content_type: str, success: bool):
    """
    Log content generation events.
    
    Args:
        logger: Logger instance
        platform: Target platform
        content_type: Type of content generated
        success: Whether generation was successful
    """
    status = "SUCCESS" if success else "FAILED"
    logger.info(f"CONTENT_GENERATION - {platform}/{content_type} - {status}")

def log_publishing_event(logger: logging.Logger, platform: str, post_id: Optional[str], success: bool):
    """
    Log publishing events.
    
    Args:
        logger: Logger instance
        platform: Target platform
        post_id: Published post ID (if available)
        success: Whether publishing was successful
    """
    status = "SUCCESS" if success else "FAILED"
    post_info = f"ID:{post_id}" if post_id else "NO_ID"
    logger.info(f"PUBLISHING - {platform} - {post_info} - {status}")

def log_performance_update(logger: logging.Logger, platform: str, metrics: dict):
    """
    Log performance metric updates.
    
    Args:
        logger: Logger instance
        platform: Platform being tracked
        metrics: Performance metrics dictionary
    """
    logger.info(f"PERFORMANCE_UPDATE - {platform} - {metrics}")

def log_optimization_event(logger: logging.Logger, optimization_type: str, improvements: dict):
    """
    Log optimization events.
    
    Args:
        logger: Logger instance
        optimization_type: Type of optimization performed
        improvements: Improvements made
    """
    logger.info(f"OPTIMIZATION - {optimization_type} - Improvements: {improvements}")