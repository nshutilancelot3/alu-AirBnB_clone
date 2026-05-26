#!/usr/bin/python3
"""This module contains unit tests for the City class."""
import unittest
import os
from datetime import datetime
from time import sleep
from models.city import City


class TestCity_instantiation(unittest.TestCase):
    """Unittests for testing instantiation of the City class."""

    def test_no_args_instantiates(self):
        """Test that City instantiates with no arguments."""
        self.assertEqual(City, type(City()))

    def test_new_instance_stored_in_objects(self):
        """Test that a new City instance is stored in the storage objects."""
        from models import storage
        self.assertIn(City(), storage.all().values())

    def test_id_is_public_str(self):
        """Test that City id is a public string attribute."""
        self.assertEqual(str, type(City().id))

    def test_state_id_is_public_class_attribute(self):
        """Test that City state_id is a public string class attribute."""
        cy = City()
        self.assertEqual(str, type(City.state_id))
        self.assertIn("state_id", dir(cy))

    def test_name_is_public_class_attribute(self):
        """Test that City name is a public string class attribute."""
        cy = City()
        self.assertEqual(str, type(City.name))
        self.assertIn("name", dir(cy))

    def test_two_cities_unique_ids(self):
        """Test that two City instances have different ids."""
        cy1 = City()
        cy2 = City()
        self.assertNotEqual(cy1.id, cy2.id)

    def test_instantiation_with_kwargs(self):
        """Test City instantiation with keyword arguments."""
        dt = datetime.now()
        dt_iso = dt.isoformat()
        cy = City(id="345", created_at=dt_iso, updated_at=dt_iso)
        self.assertEqual(cy.id, "345")
        self.assertEqual(cy.created_at, dt)
        self.assertEqual(cy.updated_at, dt)


class TestCity_save(unittest.TestCase):
    """Unittests for testing save method of the City class."""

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
        cy = City()
        sleep(0.05)
        first_updated_at = cy.updated_at
        cy.save()
        self.assertLess(first_updated_at, cy.updated_at)

    def test_save_updates_file(self):
        """Test that save writes the City to the JSON file."""
        cy = City()
        cy.save()
        cyid = "City." + cy.id
        with open("file.json", "r") as f:
            self.assertIn(cyid, f.read())


class TestCity_to_dict(unittest.TestCase):
    """Unittests for testing to_dict method of the City class."""

    def test_to_dict_type(self):
        """Test that to_dict returns a dictionary."""
        self.assertTrue(dict, type(City().to_dict()))

    def test_to_dict_contains_correct_keys(self):
        """Test that to_dict contains the expected keys."""
        cy = City()
        self.assertIn("id", cy.to_dict())
        self.assertIn("created_at", cy.to_dict())
        self.assertIn("updated_at", cy.to_dict())
        self.assertIn("__class__", cy.to_dict())

    def test_to_dict_class_name(self):
        """Test that to_dict contains the correct class name."""
        cy = City()
        self.assertEqual("City", cy.to_dict()["__class__"])


if __name__ == "__main__":
    unittest.main()
