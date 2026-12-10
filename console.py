#!/usr/bin/python3
"""Command interpreter used to manage the AirBnB objects."""
import cmd
import re
import shlex

from models import storage
from models.base_model import USE_DB
from models.engine import file_storage

# BaseModel has no database table, so it is only offered with file storage.
CLASSES = {name: cls for name, cls in file_storage.CLASSES.items()
           if not (USE_DB and name == "BaseModel")}


class HBNBCommand(cmd.Cmd):
    """Read commands typed by the user and run them."""

    prompt = "(hbnb) "

    def do_quit(self, line):
        """Quit command to exit the program"""
        return True

    def do_EOF(self, line):
        """Exit the program at end of input (Ctrl+D)"""
        print()
        return True

    def emptyline(self):
        """Do nothing when the user presses ENTER on an empty line."""

    def do_create(self, line):
        """Create an object: create <class> [<key>=<value> ...]"""
        args = line.split()
        if self._has_valid_class(args):
            obj = CLASSES[args[0]]()
            for param in args[1:]:
                key, _, text = param.partition("=")
                value = self._parse_value(text)
                reserved = key in ("id", "created_at", "updated_at")
                if (key.isidentifier() and not key.startswith("__")
                        and not reserved and value is not None):
                    setattr(obj, key, value)
            obj.save()
            print(obj.id)

    def _parse_value(self, text):
        """Return the string, float or integer in text, or else None."""
        if re.fullmatch(r'"(?:[^"\\]|\\.)*"', text):
            return text[1:-1].replace('\\"', '"').replace("_", " ")
        if re.fullmatch(r"-?\d+\.\d+", text):
            return float(text)
        if re.fullmatch(r"-?\d+", text):
            return int(text)
        return None

    def do_show(self, line):
        """Print one object: show <class> <id>"""
        obj = self._find(self._split(line))
        if obj is not None:
            print(obj)

    def do_destroy(self, line):
        """Delete one object: destroy <class> <id>"""
        obj = self._find(self._split(line))
        if obj is not None:
            storage.delete(obj)
            storage.save()

    def do_all(self, line):
        """Print all objects, or all of one class: all [<class>]"""
        args = self._split(line)
        if args and not self._has_valid_class(args):
            return
        cls = CLASSES[args[0]] if args else None
        objects = storage.all(cls).values()
        print("[{}]".format(", ".join(str(obj) for obj in objects)))

    def do_update(self, line):
        """Set an attribute: update <class> <id> <name> "<value>" """
        args = self._split(line)
        obj = self._find(args)
        if obj is None:
            return
        if len(args) < 3:
            print("** attribute name missing **")
            return
        if len(args) < 4:
            print("** value missing **")
            return
        name, value = args[2], args[3]
        current = getattr(obj, name, "")
        if isinstance(current, (int, float)):
            try:
                value = type(current)(value)
            except ValueError:
                print("** invalid value **")
                return
        setattr(obj, name, value)
        obj.save()

    def _split(self, line):
        """Split a line into words, keeping quoted text together."""
        try:
            return shlex.split(line)
        except ValueError:
            return line.split()

    def _has_valid_class(self, args):
        """Check the class name and print an error if it is wrong."""
        if not args:
            print("** class name missing **")
            return False
        if args[0] not in CLASSES:
            print("** class doesn't exist **")
            return False
        return True

    def _find(self, args):
        """Return the object named in args, or print what is wrong."""
        if not self._has_valid_class(args):
            return None
        if len(args) < 2:
            print("** instance id missing **")
            return None
        obj = storage.all().get("{}.{}".format(args[0], args[1]))
        if obj is None:
            print("** no instance found **")
        return obj


if __name__ == '__main__':
    HBNBCommand().cmdloop()
