orr"""
WSGI entry point for production deployment.
This file is used by production servers like Gunicorn, uWSGI, etc.
"""
from app import app

# Application instance for WSGI servers
application = app

# For gunicorn: gunicorn wsgi:app
# For waitress-serve: waitress-serve wsgi:app
