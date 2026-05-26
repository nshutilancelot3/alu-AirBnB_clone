#!/usr/bin/python3
"""This module contains unit tests for the Review class."""
import unittest
import os
from datetime import datetime
from time import sleep
from models.review import Review


class TestReview_instantiation(unittest.TestCase):
    """Unittests for testing instantiation of the Review class."""

    def test_no_args_instantiates(self):
        """Test that Review instantiates with no arguments."""
        self.assertEqual(Review, type(Review()))

    def test_new_instance_stored_in_objects(self):
        """Test that a new Review instance is stored in the storage objects."""
        from models import storage
        self.assertIn(Review(), storage.all().values())

    def test_id_is_public_str(self):
        """Test that Review id is a public string attribute."""
        self.assertEqual(str, type(Review().id))

    def test_place_id_is_public_class_attribute(self):
        """Test that Review place_id is a public string class attribute."""
        rv = Review()
        self.assertEqual(str, type(Review.place_id))
        self.assertIn("place_id", dir(rv))

    def test_user_id_is_public_class_attribute(self):
        """Test that Review user_id is a public string class attribute."""
        rv = Review()
        self.assertEqual(str, type(Review.user_id))
        self.assertIn("user_id", dir(rv))

    def test_text_is_public_class_attribute(self):
        """Test that Review text is a public string class attribute."""
        rv = Review()
        self.assertEqual(str, type(Review.text))
        self.assertIn("text", dir(rv))

    def test_two_reviews_unique_ids(self):
        """Test that two Review instances have different ids."""
        rv1 = Review()
        rv2 = Review()
        self.assertNotEqual(rv1.id, rv2.id)

    def test_instantiation_with_kwargs(self):
        """Test Review instantiation with keyword arguments."""
        dt = datetime.now()
        dt_iso = dt.isoformat()
        rv = Review(id="345", created_at=dt_iso, updated_at=dt_iso)
        self.assertEqual(rv.id, "345")
        self.assertEqual(rv.created_at, dt)
        self.assertEqual(rv.updated_at, dt)


class TestReview_save(unittest.TestCase):
    """Unittests for testing save method of the Review class."""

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
        rv = Review()
        sleep(0.05)
        first_updated_at = rv.updated_at
        rv.save()
        self.assertLess(first_updated_at, rv.updated_at)

    def test_save_updates_file(self):
        """Test that save writes the Review to the JSON file."""
        rv = Review()
        rv.save()
        rvid = "Review." + rv.id
        with open("file.json", "r") as f:
            self.assertIn(rvid, f.read())


class TestReview_to_dict(unittest.TestCase):
    """Unittests for testing to_dict method of the Review class."""

    def test_to_dict_type(self):
        """Test that to_dict returns a dictionary."""
        self.assertTrue(dict, type(Review().to_dict()))

    def test_to_dict_contains_correct_keys(self):
        """Test that to_dict contains the expected keys."""
        rv = Review()
        self.assertIn("id", rv.to_dict())
        self.assertIn("created_at", rv.to_dict())
        self.assertIn("updated_at", rv.to_dict())
        self.assertIn("__class__", rv.to_dict())

    def test_to_dict_class_name(self):
        """Test that to_dict contains the correct class name."""
        rv = Review()
        self.assertEqual("Review", rv.to_dict()["__class__"])


if __name__ == "__main__":
    unittest.main()
