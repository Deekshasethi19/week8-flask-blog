"""
============================================================
File Name : __init__.py

Description:
Initializes the Authentication Blueprint.

This blueprint handles all authentication-related
functionalities such as:

• User Registration
• User Login
• User Logout

============================================================
"""

# ==========================================================
# Import Required Libraries
# ==========================================================

from flask import Blueprint

# ==========================================================
# Create Authentication Blueprint
# ==========================================================

auth_bp = Blueprint(
    "auth",
    __name__
)

# Import routes after blueprint creation
# to avoid circular import issues.
from app.auth import routes

# ==========================================================
# End of File
# ==========================================================