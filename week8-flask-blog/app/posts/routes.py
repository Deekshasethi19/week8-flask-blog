"""
This file contains all routes related to blog posts.
"""

# Import required modules
from flask import render_template, redirect, url_for, flash
from flask_login import login_required, current_user

from app import db
from app.models import Post
from app.posts import posts_bp
from app.posts.forms import PostForm
from app.comments.forms import CommentForm


# -------------------------
# Create New Post
# -------------------------
@posts_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_post():

    form = PostForm()

    if form.validate_on_submit():

        # Create a new post
        post = Post(
            title=form.title.data,
            content=form.content.data,
            author=current_user
        )

        # Save post
        db.session.add(post)
        db.session.commit()

        flash("Post published successfully!", "success")
        return redirect(url_for("main.home"))

    return render_template(
        "posts/create_post.html",
        form=form
    )


# -------------------------
# View Single Post
# -------------------------
@posts_bp.route("/post/<int:post_id>")
def view_post(post_id):

    # Get selected post
    post = Post.query.get_or_404(post_id)

    # Increase view count
    post.views += 1
    db.session.commit()

    # Create comment form
    form = CommentForm()

    return render_template(
        "posts/post.html",
        post=post,
        form=form,
        comments=post.comments
    )

# -------------------------
# Edit Post
# -------------------------
@posts_bp.route("/edit/<int:post_id>", methods=["GET", "POST"])
@login_required
def edit_post(post_id):

    # Find selected post
    post = Post.query.get_or_404(post_id)

    # Allow only author to edit
    if post.author != current_user:
        flash("You are not allowed to edit this post.", "danger")
        return redirect(url_for("main.home"))

    form = PostForm()

    if form.validate_on_submit():

        # Update post
        post.title = form.title.data
        post.content = form.content.data

        db.session.commit()

        flash("Post updated successfully!", "success")

        return redirect(
            url_for(
                "posts.view_post",
                post_id=post.id
            )
        )

    # Show existing data in form
    form.title.data = post.title
    form.content.data = post.content

    return render_template(
        "posts/edit_post.html",
        form=form,
        post=post
    )


# -------------------------
# Delete Post
# -------------------------
@posts_bp.route("/delete/<int:post_id>")
@login_required
def delete_post(post_id):

    # Find selected post
    post = Post.query.get_or_404(post_id)

    # Allow only author to delete
    if post.author != current_user:
        flash("You are not allowed to delete this post.", "danger")
        return redirect(url_for("main.home"))

    # Delete post
    db.session.delete(post)
    db.session.commit()

    flash("Post deleted successfully!", "success")

    return redirect(url_for("main.home"))