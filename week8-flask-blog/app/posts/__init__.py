"""
This file creates the Posts Blueprint.
"""

# Import Blueprint
from flask import Blueprint

# Create blueprint
posts_bp = Blueprint(
    "posts",
    __name__
)

# Import routes
from app.posts import routes