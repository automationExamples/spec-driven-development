from app.models import User
from app import db


class TestUserModel:
    def test_create_user(self, app):
        with app.app_context():
            user = User(username="john", email="john@example.com")
            user.set_password("secret123")
            db.session.add(user)
            db.session.commit()

            assert user.id is not None
            assert user.username == "john"
            assert user.email == "john@example.com"

    def test_password_hashing(self, app):
        with app.app_context():
            user = User(username="john", email="john@example.com")
            user.set_password("secret123")

            assert user.password_hash != "secret123"
            assert user.check_password("secret123") is True
            assert user.check_password("wrongpassword") is False

    def test_to_dict(self, app):
        with app.app_context():
            user = User(username="john", email="john@example.com")
            user.set_password("secret123")
            db.session.add(user)
            db.session.commit()

            user_dict = user.to_dict()
            assert "id" in user_dict
            assert user_dict["username"] == "john"
            assert user_dict["email"] == "john@example.com"
            assert "password_hash" not in user_dict

    def test_unique_username(self, app):
        with app.app_context():
            user1 = User(username="john", email="john1@example.com")
            user1.set_password("secret123")
            db.session.add(user1)
            db.session.commit()

            user2 = User(username="john", email="john2@example.com")
            user2.set_password("secret456")
            db.session.add(user2)

            import sqlalchemy
            try:
                db.session.commit()
                assert False, "Should have raised an integrity error"
            except sqlalchemy.exc.IntegrityError:
                db.session.rollback()

    def test_unique_email(self, app):
        with app.app_context():
            user1 = User(username="john1", email="john@example.com")
            user1.set_password("secret123")
            db.session.add(user1)
            db.session.commit()

            user2 = User(username="john2", email="john@example.com")
            user2.set_password("secret456")
            db.session.add(user2)

            import sqlalchemy
            try:
                db.session.commit()
                assert False, "Should have raised an integrity error"
            except sqlalchemy.exc.IntegrityError:
                db.session.rollback()
