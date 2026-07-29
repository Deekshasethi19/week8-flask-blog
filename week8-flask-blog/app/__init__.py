"""
Application Factory

This module initializes the Flask application,
registers extensions, blueprints, error handlers,
and shell context.
"""

# Import required modules
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_bootstrap import Bootstrap5

# Initialize Flask extensions
db = SQLAlchemy()
migrate = Migrate()
login = LoginManager()
bootstrap = Bootstrap5()

# Login configuration
login.login_view = "auth.login"
login.login_message = "Please login to continue."
login.login_message_category = "warning"


def create_app():
    """
    Create and configure the Flask application.
    """

    # Create Flask app instance
    app = Flask(__name__)

    # Load configuration settings
    app.config.from_object("config.Config")

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    login.init_app(app)
    bootstrap.init_app(app)

    # Register Main Blueprint
    from app.main import main_bp
    app.register_blueprint(main_bp)

    # Register Authentication Blueprint
    from app.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix="/auth")

    # Register Posts Blueprint
    from app.posts import posts_bp
    app.register_blueprint(posts_bp, url_prefix="/posts")

    # Register Comments Blueprint
    from app.comments import comments_bp
    app.register_blueprint(comments_bp, url_prefix="/comments")


    # -----------------------------
    # Flask Shell Context
    # -----------------------------

    @app.shell_context_processor
    def make_shell_context():
        """
        Automatically import models
        into Flask shell.
        """
        from app.models import User, Post, Comment

        return {
            "db": db,
            "User": User,
            "Post": Post,
            "Comment": Comment
        }

    return app