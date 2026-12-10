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


class TestCommands(StorageTestCase):
    """Check the messages and actions of the other commands."""

    def run_command(self, line):
        """Run one command and return what it printed."""
        output = io.StringIO()
        with redirect_stdout(output):
            HBNBCommand().onecmd(line)
        return output.getvalue().strip()

    def test_missing_class(self):
        """A command without a class name reports it."""
        self.assertEqual(self.run_command("create"),
                         "** class name missing **")

    def test_unknown_class(self):
        """A class that does not exist is reported."""
        self.assertEqual(self.run_command("create MyModel"),
                         "** class doesn't exist **")

    def test_missing_id(self):
        """The show command needs an id."""
        self.assertEqual(self.run_command("show State"),
                         "** instance id missing **")

    def test_unknown_id(self):
        """An id that is not stored is reported."""
        self.assertEqual(self.run_command("show State 123"),
                         "** no instance found **")

    def test_destroy(self):
        """The destroy command removes the object."""
        new_id = self.run_command("create State")
        self.run_command("destroy State " + new_id)
        self.assertNotIn("State." + new_id, storage.all())

    def test_all_with_class(self):
        """The all command lists only the class that was asked for."""
        self.run_command("create State")
        self.run_command("create User")
        output = self.run_command("all State")
        self.assertIn("[State]", output)
        self.assertNotIn("[User]", output)

    def test_update_number(self):
        """Updating a number keeps it a number."""
        new_id = self.run_command("create Place")
        self.run_command("update Place {} number_rooms 3".format(new_id))
        self.assertEqual(storage.all()["Place." + new_id].number_rooms, 3)

    def test_update_missing_value(self):
        """The update command needs a value."""
        new_id = self.run_command("create State")
        output = self.run_command("update State {} name".format(new_id))
        self.assertEqual(output, "** value missing **")

    def test_documentation(self):
        """The console class and its commands are documented."""
        self.assertTrue(HBNBCommand.__doc__)
        for name in dir(HBNBCommand):
            if name.startswith("do_"):
                self.assertTrue(getattr(HBNBCommand, name).__doc__)


if __name__ == "__main__":
    unittest.main()
