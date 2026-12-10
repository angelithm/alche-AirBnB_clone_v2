#!/usr/bin/python3
"""Tests for the FileStorage class."""
import os
import unittest

from models import storage
from models.base_model import BaseModel
from models.city import City
from models.state import State
from models.user import User
from tests import StorageTestCase


class TestFileStorage(StorageTestCase):
    """Check that objects are stored, saved and loaded again."""

    def test_all(self):
        """The all method returns a dictionary."""
        self.assertIsInstance(storage.all(), dict)

    def test_new(self):
        """The new method uses <class name>.<id> as the key."""
        user = User()
        storage.new(user)
        self.assertIs(storage.all()["User." + user.id], user)

    def test_all_with_class(self):
        """Giving a class returns only the objects of that class."""
        storage.new(BaseModel())
        user = User()
        storage.new(user)
        self.assertEqual(storage.all(User), {"User." + user.id: user})

    def test_delete(self):
        """The delete method removes only the given object."""
        base = BaseModel()
        user = User()
        storage.new(base)
        storage.new(user)
        storage.delete(user)
        storage.delete(user)
        self.assertEqual(list(storage.all().values()), [base])

    def test_delete_nothing(self):
        """Calling delete with no object changes nothing."""
        storage.new(BaseModel())
        storage.delete()
        self.assertEqual(len(storage.all()), 1)

    def test_save_and_reload(self):
        """Saved objects come back with the same class and values."""
        base = BaseModel()
        user = User()
        user.first_name = "Betty"
        storage.new(base)
        storage.new(user)
        storage.save()
        storage.all().clear()
        storage.reload()
        self.assertIn("BaseModel." + base.id, storage.all())
        loaded = storage.all()["User." + user.id]
        self.assertIsInstance(loaded, User)
        self.assertEqual(loaded.first_name, "Betty")

    def test_reload_without_file(self):
        """Reloading with no file does nothing and raises no error."""
        self.assertFalse(os.path.exists(self.path))
        storage.reload()
        self.assertEqual(storage.all(), {})


    def test_state_cities(self):
        """A state lists only the cities that belong to it."""
        state = State()
        city = City(state_id=state.id)
        storage.new(city)
        storage.new(City(state_id="other"))
        self.assertEqual(state.cities, [city])

    def test_delete_unknown_object(self):
        """Deleting an object that was never stored raises no error."""
        storage.delete(BaseModel())
        self.assertEqual(storage.all(), {})

if __name__ == "__main__":
    unittest.main()
