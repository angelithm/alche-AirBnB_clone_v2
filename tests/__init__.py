#!/usr/bin/python3
"""Unit tests package, with a shared setup that protects real data."""
import os
import tempfile
import unittest

from models import storage
from models.base_model import USE_DB


@unittest.skipIf(USE_DB, "needs file storage")
class StorageTestCase(unittest.TestCase):
    """Give each test an empty storage that uses a temporary file."""

    def setUp(self):
        """Back up the stored objects and point to a temporary file."""
        self.saved_objects = dict(storage.all())
        storage.all().clear()
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "file.json")
        storage._FileStorage__file_path = self.path

    def tearDown(self):
        """Put the stored objects and the file path back."""
        del storage._FileStorage__file_path
        storage.all().clear()
        storage.all().update(self.saved_objects)
        self.folder.cleanup()
