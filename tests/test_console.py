#!/usr/bin/python3
"""Tests for creating objects with parameters in the console."""
import io
import unittest
from contextlib import redirect_stdout

from console import HBNBCommand
from models import storage
from tests import StorageTestCase


class TestCreateWithParameters(StorageTestCase):
    """Check the create command when it is given parameters."""

    def create(self, line):
        """Run a create command and return the new object."""
        output = io.StringIO()
        with redirect_stdout(output):
            HBNBCommand().onecmd("create " + line)
        class_name = line.split()[0]
        return storage.all()[class_name + "." + output.getvalue().strip()]

    def test_string(self):
        """Underscores become spaces in a quoted string."""
        place = self.create('Place name="My_little_house"')
        self.assertEqual(place.name, "My little house")

    def test_escaped_quote(self):
        """A quote with a backslash before it is kept in the string."""
        state = self.create('State name="The_\\"Golden\\"_State"')
        self.assertEqual(state.name, 'The "Golden" State')

    def test_numbers(self):
        """Whole numbers become integers and decimals become floats."""
        place = self.create("Place number_rooms=4 longitude=-122.43")
        self.assertIs(type(place.number_rooms), int)
        self.assertEqual(place.number_rooms, 4)
        self.assertIs(type(place.longitude), float)
        self.assertEqual(place.longitude, -122.43)

    def test_bad_parameters_are_skipped(self):
        """Wrong parameters are ignored and the good ones are kept."""
        state = self.create('State a=abc b="x c d="e"f" id="1" name="Ok"')
        for key in ("a", "b", "c", "d"):
            self.assertNotIn(key, state.__dict__)
        self.assertNotEqual(state.id, "1")
        self.assertEqual(state.name, "Ok")


if __name__ == "__main__":
    unittest.main()
