#!/usr/bin/python3
"""Defines the DBStorage class that saves objects in a MySQL database."""
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker

from models.base_model import Base, BaseModel
from models.engine.file_storage import CLASSES


class DBStorage:
    """Keep objects in a MySQL database using SQLAlchemy."""

    __engine = None
    __session = None

    def __init__(self):
        """Connect to the database named in the environment variables."""
        url = "mysql+mysqldb://{}:{}@{}/{}".format(
            os.getenv("HBNB_MYSQL_USER"), os.getenv("HBNB_MYSQL_PWD"),
            os.getenv("HBNB_MYSQL_HOST"), os.getenv("HBNB_MYSQL_DB"))
        self.__engine = create_engine(url, pool_pre_ping=True)
        if os.getenv("HBNB_ENV") == "test":
            Base.metadata.drop_all(self.__engine)

    def all(self, cls=None):
        """Return the objects of class cls, or all objects."""
        if cls is None:
            classes = [item for item in CLASSES.values()
                       if item is not BaseModel]
        else:
            classes = [cls]
        result = {}
        for item in classes:
            for obj in self.__session.query(item).all():
                result["{}.{}".format(item.__name__, obj.id)] = obj
        return result

    def new(self, obj):
        """Add the object to the current session."""
        self.__session.add(obj)

    def save(self):
        """Write the changes of the session to the database."""
        try:
            self.__session.commit()
        except Exception:
            self.__session.rollback()
            raise

    def delete(self, obj=None):
        """Mark obj to be deleted, if it is given."""
        if obj is not None:
            self.__session.delete(obj)

    def reload(self):
        """Create the missing tables and start a new session."""
        Base.metadata.create_all(self.__engine)
        factory = sessionmaker(bind=self.__engine, expire_on_commit=False)
        self.__session = scoped_session(factory)
