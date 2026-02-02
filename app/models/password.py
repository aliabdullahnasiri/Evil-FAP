from sqlalchemy import UniqueConstraint

from .base import db


class Password(db.Model):
    __tablename__ = "passwords"

    ssid = db.Column(db.String(255), nullable=False)
    password = db.Column(db.String(255), nullable=False)

    __table_args__ = (UniqueConstraint("ssid", "password", name="uix_ssid_password"),)
