#!/usr/bin/python3
"""Defines the State class."""
from sqlalchemy import Column, String
from sqlalchemy.orm import relationship

import models
from models.base_model import USE_DB, Base, BaseModel
from models.city import City


class State(BaseModel, Base):
    """Represent a state where places can be found."""

    __tablename__ = "states"

    if USE_DB:
        name = Column(String(128), nullable=False)
        cities = relationship(
            "City", cascade="all, delete-orphan", backref="state")
    else:
        name = ""

        @property
        def cities(self):
            """Return the cities that belong to this state."""
            return [city for city in models.storage.all(City).values()
                    if city.state_id == self.id]
