'''
Name: Deeksha
Project: Flask blog
Description: A Flask-based Personal Blog web application featuring secure user authentication, CRUD operations for blog posts, commenting functionality, SQLAlchemy database integration, Jinja2 templating, and a responsive Bootstrap interface with a clean, modular architecture.'''



"""
Run the Flask application.
"""

from app import create_app, db

app = create_app()

# Create database tables
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)