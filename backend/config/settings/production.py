from .base import *

DEBUG = False

# Strict host and CORS validation in production
ALLOWED_HOSTS = [
    h.strip()
    for h in os.getenv('ALLOWED_HOSTS', '.pythonanywhere.com,localhost,127.0.0.1').split(',')
    if h.strip()
]

CORS_ALLOW_ALL_ORIGINS = os.getenv('CORS_ALLOW_ALL_ORIGINS', 'False').lower() == 'true'
CORS_ALLOWED_ORIGINS = [
    origin.strip().rstrip('/')
    for origin in os.getenv('CORS_ALLOWED_ORIGINS', os.getenv('FRONTEND_URL', 'https://yourdomain.com')).split(',')
    if origin.strip()
]
CSRF_TRUSTED_ORIGINS = CORS_ALLOWED_ORIGINS + [
    f"https://{h.lstrip('.')}" if h.startswith('.') else f"https://{h}"
    for h in ALLOWED_HOSTS
    if h not in ('localhost', '127.0.0.1')
]

# Security headers
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = 'DENY'
SECURE_CONTENT_TYPE_NOSNIFF = True
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True
