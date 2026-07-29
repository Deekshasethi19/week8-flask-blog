"""
============================================================
File Name : forms.py

Description:
Contains all WTForms used for user authentication.

Forms Included:
1. RegistrationForm
2. LoginForm

============================================================
"""

# ==========================================================
# Import Required Libraries
# ==========================================================

from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    PasswordField,
    SubmitField
)
from wtforms.validators import (
    DataRequired,
    Email,
    EqualTo,
    Length
)

# ==========================================================
# Registration Form
# ==========================================================

class RegistrationForm(FlaskForm):
    """
    Registration form used to create
    a new user account.
    """

    # Username Field
    username = StringField(
        "Username",
        validators=[
            DataRequired(),
            Length(min=3, max=30)
        ]
    )

    # Email Field
    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    # Password Field
    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=6)
        ]
    )

    # Confirm Password Field
    confirm_password = PasswordField(
        "Confirm Password",
        validators=[
            DataRequired(),
            EqualTo(
                "password",
                message="Passwords must match."
            )
        ]
    )

    # Submit Button
    submit = SubmitField("Register")


# ==========================================================
# Login Form
# ==========================================================

class LoginForm(FlaskForm):
    """
    Login form used by registered users.
    """

    # Email Field
    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    # Password Field
    password = PasswordField(
        "Password",
        validators=[
            DataRequired()
        ]
    )

    # Submit Button
    submit = SubmitField("Login")

# ==========================================================
# End of File
# ==========================================================