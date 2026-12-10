#!/usr/bin/python3
"""Defines the Review class."""
from sqlalchemy import Column, ForeignKey, String

from models.base_model import USE_DB, Base, BaseModel


class Review(BaseModel, Base):
    """Represent what a user wrote about a place."""

    __tablename__ = "reviews"

    if USE_DB:
        text = Column(String(1024), nullable=False)
        place_id = Column(String(60), ForeignKey("places.id"), nullable=False)
        user_id = Column(String(60), ForeignKey("users.id"), nullable=False)
    else:
        place_id = ""
        user_id = ""
        text = ""
