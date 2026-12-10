#!/usr/bin/python3
"""Tests for the Amenity class."""
import unittest

from models.amenity import Amenity
from models.base_model import BaseModel
from tests import StorageTestCase


class TestAmenity(StorageTestCase):
    """Check the Amenity class."""

    def test_defaults(self):
        """An Amenity is a BaseModel with an empty name."""
        amenity = Amenity()
        self.assertIsInstance(amenity, BaseModel)
        self.assertEqual(amenity.name, "")


class TestAmenityTable(unittest.TestCase):
    """Check how Amenity is linked to its table."""

    def test_table_name(self):
        """The class uses the amenities table."""
        self.assertEqual(Amenity.__tablename__, "amenities")


if __name__ == "__main__":
    unittest.main()
