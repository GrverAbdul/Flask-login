#blueprintapp/models
from flask_login import UserMixin
from blueprintapp.extensions import db


class User(db.Model, UserMixin):

    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(250),
        nullable=False
    )

    rol = db.Column(
        db.String(20),
        default="cliente"
    )

    def get_id(self):
        return str(self.id)