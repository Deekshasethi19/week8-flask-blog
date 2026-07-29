"""
This file contains all authentication routes like
register, login and logout.
"""

# Import required modules
from flask import render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user

from app import db
from app.models import User
from app.auth import auth_bp
from app.auth.forms import RegistrationForm, LoginForm


# -------------------------
# Register
# -------------------------
@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    # If user is already logged in,
    # redirect to home page.
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))

    form = RegistrationForm()

    if form.validate_on_submit():

        # Check if username already exists
        existing_user = User.query.filter_by(
            username=form.username.data
        ).first()

        if existing_user:
            flash("Username already exists.", "danger")
            return render_template(
                "auth/register.html",
                form=form
            )

        # Check if email already exists
        existing_email = User.query.filter_by(
            email=form.email.data
        ).first()

        if existing_email:
            flash("Email is already registered.", "danger")
            return render_template(
                "auth/register.html",
                form=form
            )

        # Create new user
        new_user = User(
            username=form.username.data,
            email=form.email.data
        )

        # Save encrypted password
        new_user.set_password(form.password.data)

        # Save user in database
        db.session.add(new_user)
        db.session.commit()

        flash(
            "Registration successful! Please login.",
            "success"
        )

        return redirect(url_for("auth.login"))

    return render_template(
        "auth/register.html",
        form=form
    )


# -------------------------
# Login
# -------------------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    # If already logged in
    if current_user.is_authenticated:
        return redirect(url_for("main.home"))

    form = LoginForm()

    if form.validate_on_submit():

        # Find user using email
        user = User.query.filter_by(
            email=form.email.data
        ).first()

        # Check email and password
        if user and user.check_password(form.password.data):

            login_user(user)

            flash(
                "Login successful!",
                "success"
            )

            return redirect(url_for("main.home"))

        flash(
            "Invalid email or password.",
            "danger"
        )

    return render_template(
        "auth/login.html",
        form=form
    )


# -------------------------
# Logout
# -------------------------
@auth_bp.route("/logout")
@login_required
def logout():

    # End current user session
    logout_user()

    flash(
        "You have been logged out.",
        "info"
    )

    return redirect(url_for("main.home"))