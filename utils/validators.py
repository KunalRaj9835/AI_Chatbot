import re
import bleach
from functools import wraps
from flask import request, jsonify
from datetime import datetime, timedelta
from collections import defaultdict

# Rate limiting storage (in-memory)
request_counts = defaultdict(list)

# Configuration
MAX_MESSAGE_LENGTH = 4000
MIN_MESSAGE_LENGTH = 1
MAX_REQUESTS_PER_MINUTE = 20
ALLOWED_TAGS = ['b', 'i', 'u', 'em', 'strong', 'code', 'pre']


def sanitize_input(text):
    """Sanitize user input to prevent XSS and injection attacks"""
    if not text:
        return ""
    
    # Strip HTML tags but keep safe ones
    cleaned = bleach.clean(text, tags=[], strip=True)
    
    # Remove any null bytes
    cleaned = cleaned.replace('\x00', '')
    
    # Normalize whitespace
    cleaned = ' '.join(cleaned.split())
    
    return cleaned.strip()


def validate_message(message):
    """Validate message content"""
    errors = []
    
    if not message:
        errors.append("Message cannot be empty")
        return False, errors
    
    if len(message) < MIN_MESSAGE_LENGTH:
        errors.append(f"Message must be at least {MIN_MESSAGE_LENGTH} character")
    
    if len(message) > MAX_MESSAGE_LENGTH:
        errors.append(f"Message cannot exceed {MAX_MESSAGE_LENGTH} characters")
    
    # Check for suspicious patterns
    suspicious_patterns = [
        r'<script[^>]*>',
        r'javascript:',
        r'on\w+\s*=',
        r'data:text/html',
    ]
    
    for pattern in suspicious_patterns:
        if re.search(pattern, message, re.IGNORECASE):
            errors.append("Message contains invalid content")
            break
    
    return len(errors) == 0, errors


def validate_username(username):
    """Validate username"""
    errors = []
    
    if not username:
        errors.append("Username is required")
        return False, errors
    
    if len(username) < 3:
        errors.append("Username must be at least 3 characters")
    
    if len(username) > 30:
        errors.append("Username cannot exceed 30 characters")
    
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        errors.append("Username can only contain letters, numbers, and underscores")
    
    return len(errors) == 0, errors


def validate_email(email):
    """Validate email format"""
    errors = []
    
    if not email:
        errors.append("Email is required")
        return False, errors
    
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email):
        errors.append("Invalid email format")
    
    return len(errors) == 0, errors


def validate_password(password):
    """Validate password strength"""
    errors = []
    
    if not password:
        errors.append("Password is required")
        return False, errors
    
    if len(password) < 6:
        errors.append("Password must be at least 6 characters")
    
    if len(password) > 128:
        errors.append("Password is too long")
    
    return len(errors) == 0, errors


def rate_limit(max_requests=MAX_REQUESTS_PER_MINUTE, window_seconds=60):
    """Rate limiting decorator"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            # Get client identifier (IP or user ID)
            client_id = request.remote_addr
            
            now = datetime.now()
            window_start = now - timedelta(seconds=window_seconds)
            
            # Clean old requests
            request_counts[client_id] = [
                req_time for req_time in request_counts[client_id]
                if req_time > window_start
            ]
            
            # Check rate limit
            if len(request_counts[client_id]) >= max_requests:
                return jsonify({
                    "error": "Rate limit exceeded. Please wait before sending more messages."
                }), 429
            
            # Record this request
            request_counts[client_id].append(now)
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator


def get_client_ip():
    """Get client IP address"""
    if request.headers.get('X-Forwarded-For'):
        return request.headers.get('X-Forwarded-For').split(',')[0].strip()
    return request.remote_addr
