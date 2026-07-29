"""
This file contains all forms related to blog posts.
"""

# Import required modules
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length


class PostForm(FlaskForm):
    """
    Form used to create and edit blog posts.
    """

    # Post title
    title = StringField(
        "Title",
        validators=[
            DataRequired(),
            Length(min=5, max=200)
        ]
    )

    # Post content
    content = TextAreaField(
        "Content",
        validators=[
            DataRequired(),
            Length(min=20)
        ]
    )

    # Submit button
    submit = SubmitField("Publish")