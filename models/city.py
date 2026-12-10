#!/usr/bin/python3
"""Defines the City class."""
from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.orm import relationship

from models.base_model import USE_DB, Base, BaseModel


class City(BaseModel, Base):
    """Represent a city that belongs to a state."""

    __tablename__ = "cities"

    if USE_DB:
        name = Column(String(128), nullable=False)
        state_id = Column(String(60), ForeignKey("states.id"), nullable=False)
        places = relationship(
            "Place", cascade="all, delete-orphan", backref="cities")
    else:
        state_id = ""
        name = ""
