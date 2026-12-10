#!/usr/bin/python3
"""Defines the BaseModel class shared by every AirBnB object."""
import os
import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, String
from sqlalchemy.orm import declarative_base

import models

USE_DB = os.getenv("HBNB_TYPE_STORAGE") == "db"
Base = declarative_base()


class BaseModel:
    """Hold the id, dates and methods that every model needs."""

    id = Column(String(60), primary_key=True, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    def __init__(self, *args, **kwargs):
        """Create a new object, using any values given by name."""
        self.id = str(uuid.uuid4())
        self.created_at = datetime.utcnow()
        self.updated_at = self.created_at
        for key, value in kwargs.items():
            if key in ("created_at", "updated_at") and isinstance(value, str):
                value = datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%f")
            if key != "__class__":
                setattr(self, key, value)

    def __str__(self):
        """Return the readable text form of the object."""
        return "[{}] ({}) {}".format(
            type(self).__name__, self.id, self._attributes())

    def save(self):
        """Record the time of this change and save the object."""
        self.updated_at = datetime.utcnow()
        models.storage.new(self)
        models.storage.save()

    def delete(self):
        """Delete this object from the storage."""
        models.storage.delete(self)

    def to_dict(self):
        """Return the object as a dictionary of simple values."""
        result = self._attributes()
        result["__class__"] = type(self).__name__
        for key in ("created_at", "updated_at"):
            result[key] = result[key].isoformat(timespec="microseconds")
        return result

    def _attributes(self):
        """Return a copy of the attributes without SQLAlchemy's own."""
        result = dict(self.__dict__)
        result.pop("_sa_instance_state", None)
        return result
