#!/usr/bin/python3
"""Defines the Amenity class."""
from sqlalchemy import Column, String

from models.base_model import USE_DB, Base, BaseModel


class Amenity(BaseModel, Base):
    """Represent a feature of a place, such as Wifi."""

    __tablename__ = "amenities"

    if USE_DB:
        name = Column(String(128), nullable=False)
    else:
        name = ""
