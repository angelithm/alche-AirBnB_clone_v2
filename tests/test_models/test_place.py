#!/usr/bin/python3
"""Tests for the Place class."""
import unittest

from models import storage
from models.amenity import Amenity
from models.base_model import BaseModel
from models.place import Place
from models.review import Review
from tests import StorageTestCase


class TestPlace(StorageTestCase):
    """Check the Place class."""

    def test_defaults(self):
        """A Place is a BaseModel with the expected default values."""
        place = Place()
        self.assertIsInstance(place, BaseModel)
        for name in ("city_id", "user_id", "name", "description"):
            self.assertEqual(getattr(place, name), "")
        for name in ("number_rooms", "number_bathrooms",
                     "max_guest", "price_by_night"):
            self.assertIs(type(getattr(place, name)), int)
        self.assertIs(type(place.latitude), float)
        self.assertIs(type(place.longitude), float)
        self.assertEqual(place.amenity_ids, [])

    def test_reviews_and_amenities(self):
        """A Place finds its reviews and its linked amenities."""
        place = Place()
        review = Review(place_id=place.id)
        amenity = Amenity(name="Wifi")
        storage.new(review)
        storage.new(amenity)
        place.amenities = amenity
        place.amenities = "not an amenity"
        self.assertEqual(place.reviews, [review])
        self.assertEqual(place.amenities, [amenity])


class TestPlaceTable(unittest.TestCase):
    """Check how Place is linked to its table."""

    def test_table_name(self):
        """The class uses the places table."""
        self.assertEqual(Place.__tablename__, "places")


if __name__ == "__main__":
    unittest.main()
