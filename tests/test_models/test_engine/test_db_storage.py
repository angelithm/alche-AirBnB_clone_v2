#!/usr/bin/python3
"""Tests for the DBStorage class, checked directly with MySQLdb."""
import io
import os
import unittest
from contextlib import redirect_stdout

from console import HBNBCommand
from models import storage
from models.amenity import Amenity
from models.base_model import USE_DB
from models.city import City
from models.place import Place
from models.review import Review
from models.state import State
from models.user import User


def count(table):
    """Return the number of rows in a table, without using SQLAlchemy."""
    import MySQLdb
    database = MySQLdb.connect(
        host=os.getenv("HBNB_MYSQL_HOST"), user=os.getenv("HBNB_MYSQL_USER"),
        passwd=os.getenv("HBNB_MYSQL_PWD"), db=os.getenv("HBNB_MYSQL_DB"))
    cursor = database.cursor()
    cursor.execute("SELECT COUNT(*) FROM {}".format(table))
    total = cursor.fetchone()[0]
    database.close()
    return total


@unittest.skipUnless(USE_DB, "needs database storage")
class TestDBStorage(unittest.TestCase):
    """Check that objects reach the MySQL database."""

    def test_console_create(self):
        """Creating a state in the console adds one row."""
        before = count("states")
        with redirect_stdout(io.StringIO()):
            HBNBCommand().onecmd('create State name="California"')
        self.assertEqual(count("states"), before + 1)

    def test_all(self):
        """The all method returns saved objects under their keys."""
        state = State(name="Nevada")
        state.save()
        key = "State." + state.id
        self.assertIs(storage.all(State)[key], state)
        self.assertIn(key, storage.all())

    def test_delete_state_deletes_cities(self):
        """Deleting a state also deletes its cities."""
        states, cities = count("states"), count("cities")
        state = State(name="Arizona")
        state.save()
        City(state_id=state.id, name="Phoenix").save()
        self.assertEqual(count("cities"), cities + 1)
        state.delete()
        storage.save()
        self.assertEqual(count("states"), states)
        self.assertEqual(count("cities"), cities)

    def test_linked_models(self):
        """Places, reviews and amenities are saved and linked."""
        state = State(name="Texas")
        state.save()
        city = City(state_id=state.id, name="Austin")
        city.save()
        user = User(email="a@b.com", password="pwd")
        user.save()
        place = Place(city_id=city.id, user_id=user.id, name="House")
        place.save()
        reviews, links = count("reviews"), count("place_amenity")
        Review(place_id=place.id, user_id=user.id, text="Nice").save()
        amenity = Amenity(name="Wifi")
        amenity.save()
        place.amenities.append(amenity)
        storage.save()
        self.assertEqual(count("reviews"), reviews + 1)
        self.assertEqual(count("place_amenity"), links + 1)


    def test_new_without_save(self):
        """An object is not in the table before save is called."""
        before = count("states")
        storage.new(State(name="Utah"))
        self.assertEqual(count("states"), before)
        storage.save()
        self.assertEqual(count("states"), before + 1)

    def test_delete(self):
        """Deleting and saving removes the row."""
        amenity = Amenity(name="Oven")
        amenity.save()
        before = count("amenities")
        storage.delete(amenity)
        storage.save()
        self.assertEqual(count("amenities"), before - 1)

if __name__ == "__main__":
    unittest.main()
