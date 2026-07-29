"""
This file contains the main routes
like home page and profile page.
"""

# Import required modules
from flask import render_template
from flask_login import login_required, current_user

from app.main import main_bp
from app.models import User, Post, Comment


# -------------------------
# Home Page
# -------------------------
@main_bp.route("/")
@main_bp.route("/home")
def home():

    # Get all published posts
    posts = Post.query.filter_by(
        published=True
    ).order_by(
        Post.timestamp.desc()
    ).all()

    # Get recent comments
    recent_comments = Comment.query.order_by(
        Comment.timestamp.desc()
    ).limit(5).all()

    # Blog statistics
    total_posts = Post.query.count()
    total_users = User.query.count()
    total_comments = Comment.query.count()

    return render_template(
        "main/index.html",
        posts=posts,
        recent_comments=recent_comments,
        total_posts=total_posts,
        total_users=total_users,
        total_comments=total_comments
    )


# -------------------------
# Profile Page
# -------------------------
@main_bp.route("/profile")
@login_required
def profile():

    return render_template(
        "main/profile.html",
        user=current_user
    )