#!/usr/bin/python3
"""Tests for the State class."""
import unittest

from models.base_model import BaseModel
from models.state import State
from tests import StorageTestCase


class TestState(StorageTestCase):
    """Check the State class."""

    def test_defaults(self):
        """A State is a BaseModel with an empty name."""
        state = State()
        self.assertIsInstance(state, BaseModel)
        self.assertEqual(state.name, "")


class TestStateTable(unittest.TestCase):
    """Check how State is linked to its table."""

    def test_table_name(self):
        """The class uses the states table."""
        self.assertEqual(State.__tablename__, "states")


if __name__ == "__main__":
    unittest.main()
