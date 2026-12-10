#!/usr/bin/python3
"""Tests for the Review class."""
import unittest

from models.base_model import BaseModel
from models.review import Review
from tests import StorageTestCase


class TestReview(StorageTestCase):
    """Check the Review class."""

    def test_defaults(self):
        """A Review is a BaseModel with empty text attributes."""
        review = Review()
        self.assertIsInstance(review, BaseModel)
        for name in ("place_id", "user_id", "text"):
            self.assertEqual(getattr(review, name), "")


class TestReviewTable(unittest.TestCase):
    """Check how Review is linked to its table."""

    def test_table_name(self):
        """The class uses the reviews table."""
        self.assertEqual(Review.__tablename__, "reviews")


if __name__ == "__main__":
    unittest.main()
