#!/usr/bin/python3
"""This module contains unit tests for the User class."""
import unittest
import os
from datetime import datetime
from time import sleep
from models.user import User


class TestUser_instantiation(unittest.TestCase):
    """Unittests for testing instantiation of the User class."""

    def test_no_args_instantiates(self):
        """Test that User instantiates with no arguments."""
        self.assertEqual(User, type(User()))

    def test_new_instance_stored_in_objects(self):
        """Test that a new User instance is stored in the storage objects."""
        from models import storage
        self.assertIn(User(), storage.all().values())

    def test_id_is_public_str(self):
        """Test that User id is a public string attribute."""
        self.assertEqual(str, type(User().id))

    def test_created_at_is_public_datetime(self):
        """Test that User created_at is a public datetime attribute."""
        self.assertEqual(datetime, type(User().created_at))

    def test_updated_at_is_public_datetime(self):
        """Test that User updated_at is a public datetime attribute."""
        self.assertEqual(datetime, type(User().updated_at))

    def test_email_is_public_str(self):
        """Test that User email is a public string class attribute."""
        self.assertEqual(str, type(User.email))

    def test_password_is_public_str(self):
        """Test that User password is a public string class attribute."""
        self.assertEqual(str, type(User.password))

    def test_first_name_is_public_str(self):
        """Test that User first_name is a public string class attribute."""
        self.assertEqual(str, type(User.first_name))

    def test_last_name_is_public_str(self):
        """Test that User last_name is a public string class attribute."""
        self.assertEqual(str, type(User.last_name))

    def test_two_users_unique_ids(self):
        """Test that two User instances have different ids."""
        us1 = User()
        us2 = User()
        self.assertNotEqual(us1.id, us2.id)

    def test_two_users_different_created_at(self):
        """Test that two User instances have different created_at times."""
        us1 = User()
        sleep(0.05)
        us2 = User()
        self.assertLess(us1.created_at, us2.created_at)

    def test_str_representation(self):
        """Test the string representation of User."""
        dt = datetime.now()
        dt_repr = repr(dt)
        us = User()
        us.id = "123456"
        us.created_at = us.updated_at = dt
        usstr = us.__str__()
        self.assertIn("[User] (123456)", usstr)
        self.assertIn("'id': '123456'", usstr)
        self.assertIn("'created_at': " + dt_repr, usstr)
        self.assertIn("'updated_at': " + dt_repr, usstr)

    def test_instantiation_with_kwargs(self):
        """Test User instantiation with keyword arguments."""
        dt = datetime.now()
        dt_iso = dt.isoformat()
        us = User(id="345", created_at=dt_iso, updated_at=dt_iso)
        self.assertEqual(us.id, "345")
        self.assertEqual(us.created_at, dt)
        self.assertEqual(us.updated_at, dt)


class TestUser_save(unittest.TestCase):
    """Unittests for testing save method of the User class."""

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

    def test_one_save(self):
        """Test that one save updates updated_at."""
        us = User()
        sleep(0.05)
        first_updated_at = us.updated_at
        us.save()
        self.assertLess(first_updated_at, us.updated_at)

    def test_save_updates_file(self):
        """Test that save writes the User to the JSON file."""
        us = User()
        us.save()
        usid = "User." + us.id
        with open("file.json", "r") as f:
            self.assertIn(usid, f.read())


class TestUser_to_dict(unittest.TestCase):
    """Unittests for testing to_dict method of the User class."""

    def test_to_dict_type(self):
        """Test that to_dict returns a dictionary."""
        self.assertTrue(dict, type(User().to_dict()))

    def test_to_dict_contains_correct_keys(self):
        """Test that to_dict contains the expected keys."""
        us = User()
        self.assertIn("id", us.to_dict())
        self.assertIn("created_at", us.to_dict())
        self.assertIn("updated_at", us.to_dict())
        self.assertIn("__class__", us.to_dict())

    def test_to_dict_class_name(self):
        """Test that to_dict contains the correct class name."""
        us = User()
        self.assertEqual("User", us.to_dict()["__class__"])

    def test_to_dict_datetime_attributes_are_strs(self):
        """Test that datetime attributes in to_dict are strings."""
        us = User()
        us_dict = us.to_dict()
        self.assertEqual(str, type(us_dict["created_at"]))
        self.assertEqual(str, type(us_dict["updated_at"]))


if __name__ == "__main__":
    unittest.main()
