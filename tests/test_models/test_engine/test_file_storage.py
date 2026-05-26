#!/usr/bin/python3
"""This module contains unit tests for the FileStorage class."""
import unittest
import os
from models.engine.file_storage import FileStorage
from models.base_model import BaseModel
from models.user import User
from models.state import State
from models.city import City
from models.amenity import Amenity
from models.place import Place
from models.review import Review


class TestFileStorage_instantiation(unittest.TestCase):
    """Unittests for testing instantiation of the FileStorage class."""

    def test_FileStorage_instantiation_no_args(self):
        """Test that FileStorage instantiates with no arguments."""
        self.assertEqual(type(FileStorage()), FileStorage)

    def test_FileStorage_instantiation_with_arg(self):
        """Test that FileStorage raises TypeError with an argument."""
        with self.assertRaises(TypeError):
            FileStorage(None)

    def test_FileStorage_file_path_is_private_str(self):
        """Test that FileStorage __file_path is a private string."""
        self.assertEqual(str, type(FileStorage._FileStorage__file_path))

    def test_FileStorage_objects_is_private_dict(self):
        """Test that FileStorage __objects is a private dictionary."""
        self.assertEqual(dict, type(FileStorage._FileStorage__objects))

    def test_storage_initializes(self):
        """Test that the global storage instance initializes correctly."""
        from models import storage
        self.assertEqual(type(storage), FileStorage)


class TestFileStorage_methods(unittest.TestCase):
    """Unittests for testing methods of the FileStorage class."""

    @classmethod
    def setUp(self):
        """Set up test fixtures."""
        try:
            os.rename("file.json", "tmp")
        except IOError:
            pass

    @classmethod
    def tearDown(self):
        """Tear down test fixtures."""
        try:
            os.remove("file.json")
        except IOError:
            pass
        try:
            os.rename("tmp", "file.json")
        except IOError:
            pass
        FileStorage._FileStorage__objects = {}

    def test_all(self):
        """Test that all returns a dictionary."""
        from models import storage
        self.assertEqual(dict, type(storage.all()))

    def test_all_with_arg(self):
        """Test that all raises TypeError when given an argument."""
        from models import storage
        with self.assertRaises(TypeError):
            storage.all(None)

    def test_new(self):
        """Test that new adds an object to __objects."""
        from models import storage
        bm = BaseModel()
        us = User()
        st = State()
        pl = Place()
        cy = City()
        am = Amenity()
        rv = Review()
        storage.new(bm)
        storage.new(us)
        storage.new(st)
        storage.new(pl)
        storage.new(cy)
        storage.new(am)
        storage.new(rv)
        self.assertIn("BaseModel." + bm.id, storage.all().keys())
        self.assertIn(bm, storage.all().values())
        self.assertIn("User." + us.id, storage.all().keys())
        self.assertIn(us, storage.all().values())
        self.assertIn("State." + st.id, storage.all().keys())
        self.assertIn(st, storage.all().values())
        self.assertIn("Place." + pl.id, storage.all().keys())
        self.assertIn(pl, storage.all().values())
        self.assertIn("City." + cy.id, storage.all().keys())
        self.assertIn(cy, storage.all().values())
        self.assertIn("Amenity." + am.id, storage.all().keys())
        self.assertIn(am, storage.all().values())
        self.assertIn("Review." + rv.id, storage.all().keys())
        self.assertIn(rv, storage.all().values())

    def test_new_with_args(self):
        """Test that new raises TypeError when given extra arguments."""
        from models import storage
        with self.assertRaises(TypeError):
            storage.new(BaseModel(), 1)

    def test_save(self):
        """Test that save writes objects to the JSON file."""
        from models import storage
        bm = BaseModel()
        us = User()
        st = State()
        pl = Place()
        cy = City()
        am = Amenity()
        rv = Review()
        storage.new(bm)
        storage.new(us)
        storage.new(st)
        storage.new(pl)
        storage.new(cy)
        storage.new(am)
        storage.new(rv)
        storage.save()
        save_text = ""
        with open("file.json", "r") as f:
            save_text = f.read()
            self.assertIn("BaseModel." + bm.id, save_text)
            self.assertIn("User." + us.id, save_text)
            self.assertIn("State." + st.id, save_text)
            self.assertIn("Place." + pl.id, save_text)
            self.assertIn("City." + cy.id, save_text)
            self.assertIn("Amenity." + am.id, save_text)
            self.assertIn("Review." + rv.id, save_text)

    def test_save_with_arg(self):
        """Test that save raises TypeError when given an argument."""
        from models import storage
        with self.assertRaises(TypeError):
            storage.save(None)

    def test_reload(self):
        """Test that reload correctly restores objects from the JSON file."""
        from models import storage
        bm = BaseModel()
        us = User()
        st = State()
        pl = Place()
        cy = City()
        am = Amenity()
        rv = Review()
        storage.new(bm)
        storage.new(us)
        storage.new(st)
        storage.new(pl)
        storage.new(cy)
        storage.new(am)
        storage.new(rv)
        storage.save()
        storage.reload()
        objs = FileStorage._FileStorage__objects
        self.assertIn("BaseModel." + bm.id, objs)
        self.assertIn("User." + us.id, objs)
        self.assertIn("State." + st.id, objs)
        self.assertIn("Place." + pl.id, objs)
        self.assertIn("City." + cy.id, objs)
        self.assertIn("Amenity." + am.id, objs)
        self.assertIn("Review." + rv.id, objs)

    def test_reload_with_arg(self):
        """Test that reload raises TypeError when given an argument."""
        from models import storage
        with self.assertRaises(TypeError):
            storage.reload(None)

    def test_reload_no_file(self):
        """Test that reload does not raise an error if file doesn't exist."""
        from models import storage
        try:
            os.remove("file.json")
        except IOError:
            pass
        try:
            storage.reload()
        except Exception as e:
            self.fail("reload() raised {} unexpectedly".format(e))


if __name__ == "__main__":
    unittest.main()
