from app import create_app, db
from app.models import User, Post, Comment

app = create_app()

with app.app_context():
    db.create_all()

    # Agar data pehle se hai to dobara mat banao
    if User.query.first():
        print("Sample data already exists!")
        exit()

    # Users
    u1 = User(username="Rahul", email="rahul@example.com")
    u1.set_password("123456")

    u2 = User(username="Priya", email="priya@example.com")
    u2.set_password("123456")

    u3 = User(username="Aman", email="aman@example.com")
    u3.set_password("123456")

    db.session.add_all([u1, u2, u3])
    db.session.commit()

    # Posts
    posts = [
        Post(title="Getting Started with Flask",
             content="Flask is a lightweight Python framework that makes web development simple and fun.",
             author=u1),

        Post(title="Python Tips for Beginners",
             content="Practice every day, build small projects and learn by making mistakes.",
             author=u2),

        Post(title="Why I Love Programming",
             content="Programming allows us to solve real life problems creatively.",
             author=u3),

        Post(title="My First Blog",
             content="This is my first blog post created using Flask and SQLAlchemy.",
             author=u1),

        Post(title="Learning Web Development",
             content="HTML, CSS, Bootstrap and Flask together make a great combination.",
             author=u2),

        Post(title="Database Basics",
             content="SQLAlchemy helps us work with databases easily using Python classes.",
             author=u3),
    ]

    db.session.add_all(posts)
    db.session.commit()

    # Comments
    comments = [
        Comment(content="Great article!", author=u2, post=posts[0]),
        Comment(content="Very helpful.", author=u3, post=posts[0]),
        Comment(content="Thanks for sharing.", author=u1, post=posts[1]),
        Comment(content="Nice explanation.", author=u2, post=posts[2]),
        Comment(content="Keep posting!", author=u3, post=posts[3]),
    ]

    db.session.add_all(comments)
    db.session.commit()

    print("Sample data inserted successfully!")