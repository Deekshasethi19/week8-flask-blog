"""
Configuration file for the Flask application.
"""

import os


class Config:

    # Secret key for forms and sessions
    SECRET_KEY = os.environ.get("SECRET_KEY") or "my-secret-key"

    # Database configuration
    SQLALCHEMY_DATABASE_URI = "sqlite:///blog.db"

    # Disable modification tracking
    SQLALCHEMY_TRACK_MODIFICATIONS = False