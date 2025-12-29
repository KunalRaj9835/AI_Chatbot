import logging
import os
from datetime import datetime
from logging.handlers import RotatingFileHandler

# Create logs directory
LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'logs')
os.makedirs(LOG_DIR, exist_ok=True)

# Configure formatters
detailed_formatter = logging.Formatter(
    '[%(asctime)s] %(levelname)s in %(module)s: %(message)s'
)

simple_formatter = logging.Formatter(
    '%(asctime)s - %(levelname)s - %(message)s'
)


def setup_logger(name, log_file, level=logging.INFO):
    """Create a logger with file and console handlers"""
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Avoid duplicate handlers
    if logger.handlers:
        return logger
    
    # File handler with rotation
    file_handler = RotatingFileHandler(
        os.path.join(LOG_DIR, log_file),
        maxBytes=5*1024*1024,  # 5MB
        backupCount=5
    )
    file_handler.setFormatter(detailed_formatter)
    file_handler.setLevel(level)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(simple_formatter)
    console_handler.setLevel(logging.WARNING)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger


# Application loggers
app_logger = setup_logger('app', 'app.log')
auth_logger = setup_logger('auth', 'auth.log')
chat_logger = setup_logger('chat', 'chat.log')
error_logger = setup_logger('error', 'error.log', logging.ERROR)


def log_chat(user_id, message_type, content_preview):
    """Log chat interactions"""
    chat_logger.info(f"User {user_id} | {message_type} | {content_preview[:100]}...")


def log_auth(action, user_identifier, success=True, ip_address=None):
    """Log authentication events"""
    status = "SUCCESS" if success else "FAILED"
    auth_logger.info(f"{action} | {status} | User: {user_identifier} | IP: {ip_address}")


def log_error(error_type, message, user_id=None):
    """Log errors"""
    error_logger.error(f"{error_type} | User: {user_id} | {message}")


def log_app(message, level='info'):
    """Log general application events"""
    getattr(app_logger, level)(message)
