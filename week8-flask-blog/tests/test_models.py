"""
Basic tests for database models.
"""

from app.models import User


def test_password_hash():

    user = User(username="test")

    user.set_password("123456")

    assert user.check_password("123456")