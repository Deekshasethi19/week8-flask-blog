"""
============================================================
File Name : models.py

Description:
This module contains all database models used in the
Personal Blog application.

Models Included:
1. User
2. Post
3. Comment

These models define the database schema and relationships
between users, blog posts, and comments.

Author : <Your Name>
============================================================
"""

# ==========================================================
# Import Required Libraries
# ==========================================================

from datetime import datetime

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from app import db, login


# ==========================================================
# User Loader
# ==========================================================

@login.user_loader
def load_user(user_id):
    """
    Reload the user object from the user ID stored in session.

    Parameters:
        user_id (int): Logged in user's ID.

    Returns:
        User object if found.
    """
    return User.query.get(int(user_id))


# ==========================================================
# User Model
# ==========================================================

class User(UserMixin, db.Model):
    """
    Represents a registered user.

    This model stores user account information and
    manages authentication.

    Relationships:
        One User -> Many Posts
        One User -> Many Comments
    """

    # -------------------------
    # Primary Key
    # -------------------------
    id = db.Column(db.Integer, primary_key=True)

    # -------------------------
    # User Information
    # -------------------------
    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False,
        index=True
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False,
        index=True
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    about_me = db.Column(
        db.String(300),
        default=""
    )

    # -------------------------
    # Account Information
    # -------------------------
    member_since = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    last_seen = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # -------------------------
    # Relationships
    # -------------------------
    posts = db.relationship(
        "Post",
        backref="author",
        lazy=True,
        cascade="all, delete"
    )

    comments = db.relationship(
        "Comment",
        backref="author",
        lazy=True,
        cascade="all, delete"
    )

    # ======================================================
    # Password Methods
    # ======================================================

    def set_password(self, password):
        """
        Encrypt and store the user's password.

        Parameters:
            password (str): Plain text password.
        """

        # Store hashed password instead of plain text
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """
        Verify the entered password.

        Parameters:
            password (str): Password entered by user.

        Returns:
            bool: True if password matches.
        """
        return check_password_hash(
            self.password_hash,
            password
        )

    def __repr__(self):
        """
        String representation of User object.
        """
        return f"<User {self.username}>"


# ==========================================================
# Post Model
# ==========================================================

class Post(db.Model):
    """
    Represents a blog post written by a user.

    Relationships:
        One Post -> Many Comments
    """

    # -------------------------
    # Primary Key
    # -------------------------
    id = db.Column(db.Integer, primary_key=True)

    # -------------------------
    # Post Details
    # -------------------------
    title = db.Column(
        db.String(200),
        nullable=False
    )

    content = db.Column(
        db.Text,
        nullable=False
    )

    # -------------------------
    # Date & Time
    # -------------------------
    timestamp = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        index=True
    )

    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # -------------------------
    # Additional Information
    # -------------------------
    published = db.Column(
        db.Boolean,
        default=True
    )

    views = db.Column(
        db.Integer,
        default=0
    )

    # -------------------------
    # Foreign Key
    # -------------------------
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    # -------------------------
    # Relationship
    # -------------------------
    comments = db.relationship(
        "Comment",
        backref="post",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        """
        String representation of Post object.
        """
        return f"<Post {self.title}>"


# ==========================================================
# Comment Model
# ==========================================================

class Comment(db.Model):
    """
    Represents comments made by users
    on blog posts.
    """

    # -------------------------
    # Primary Key
    # -------------------------
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # -------------------------
    # Comment Content
    # -------------------------
    content = db.Column(
        db.Text,
        nullable=False
    )

    timestamp = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        index=True
    )

    approved = db.Column(
        db.Boolean,
        default=True
    )

    # -------------------------
    # Foreign Keys
    # -------------------------
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.id"),
        nullable=False
    )

    post_id = db.Column(
        db.Integer,
        db.ForeignKey("post.id"),
        nullable=False
    )

    def __repr__(self):
        """
        String representation of Comment object.
        """
        return f"<Comment {self.id}>"

# ==========================================================
# End of File
# ==========================================================