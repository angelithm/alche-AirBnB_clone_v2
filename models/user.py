#!/usr/bin/python3
"""Defines the User class."""
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

from models.base_model import USE_DB, Base, BaseModel


class User(BaseModel, Base):
    """Represent a person who uses the application."""

    __tablename__ = "users"

    if USE_DB:
        email = Column(String(128), nullable=False)
        password = Column(String(128), nullable=False)
        first_name = Column(String(128), nullable=True)
        last_name = Column(String(128), nullable=True)
        places = relationship(
            "Place", cascade="all, delete-orphan", backref="user")
        reviews = relationship(
            "Review", cascade="all, delete-orphan", backref="user")
    else:
        email = ""
        password = ""
        first_name = ""
        last_name = ""
