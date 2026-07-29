"""
This file contains routes related to comments.
"""

# Import required modules
from flask import redirect, url_for, flash
from flask_login import login_required, current_user

from app import db
from app.models import Post, Comment
from app.comments import comments_bp
from app.comments.forms import CommentForm


# -------------------------
# Add Comment
# -------------------------
@comments_bp.route("/add/<int:post_id>", methods=["POST"])
@login_required
def add_comment(post_id):

    # Find selected post
    post = Post.query.get_or_404(post_id)

    form = CommentForm()

    if form.validate_on_submit():

        # Create new comment
        comment = Comment(
            content=form.content.data,
            author=current_user,
            post=post
        )

        # Save comment
        db.session.add(comment)
        db.session.commit()

        flash(
            "Comment added successfully!",
            "success"
        )

    else:
        flash(
            "Comment cannot be empty.",
            "danger"
        )

    return redirect(
        url_for(
            "posts.view_post",
            post_id=post.id
        )
    )