"""
This file contains the comment form.
"""

# Import required modules
from flask_wtf import FlaskForm
from wtforms import TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length


class CommentForm(FlaskForm):
    """
    Form used to add comments.
    """

    # Comment field
    content = TextAreaField(
        "Write a Comment",
        validators=[
            DataRequired(),
            Length(min=2, max=500)
        ]
    )

    # Submit button
    submit = SubmitField("Post Comment")