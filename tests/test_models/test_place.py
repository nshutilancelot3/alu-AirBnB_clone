#!/usr/bin/python3
"""This module contains unit tests for the Place class."""
import unittest
import os
from datetime import datetime
from time import sleep
from models.place import Place


class TestPlace_instantiation(unittest.TestCase):
    """Unittests for testing instantiation of the Place class."""

    def test_no_args_instantiates(self):
        """Test that Place instantiates with no arguments."""
        self.assertEqual(Place, type(Place()))

    def test_new_instance_stored_in_objects(self):
        """Test that a new Place instance is stored in the storage objects."""
        from models import storage
        self.assertIn(Place(), storage.all().values())

    def test_id_is_public_str(self):
        """Test that Place id is a public string attribute."""
        self.assertEqual(str, type(Place().id))

    def test_city_id_is_public_class_attribute(self):
        """Test that Place city_id is a public string class attribute."""
        pl = Place()
        self.assertEqual(str, type(Place.city_id))
        self.assertIn("city_id", dir(pl))

    def test_user_id_is_public_class_attribute(self):
        """Test that Place user_id is a public string class attribute."""
        pl = Place()
        self.assertEqual(str, type(Place.user_id))
        self.assertIn("user_id", dir(pl))

    def test_name_is_public_class_attribute(self):
        """Test that Place name is a public string class attribute."""
        pl = Place()
        self.assertEqual(str, type(Place.name))
        self.assertIn("name", dir(pl))

    def test_number_rooms_is_public_class_attribute(self):
        """Test that Place number_rooms is a public int class attribute."""
        pl = Place()
        self.assertEqual(int, type(Place.number_rooms))
        self.assertIn("number_rooms", dir(pl))

    def test_number_bathrooms_is_public_class_attribute(self):
        """Test that Place number_bathrooms is a public int class attribute."""
        pl = Place()
        self.assertEqual(int, type(Place.number_bathrooms))
        self.assertIn("number_bathrooms", dir(pl))

    def test_max_guest_is_public_class_attribute(self):
        """Test that Place max_guest is a public int class attribute."""
        pl = Place()
        self.assertEqual(int, type(Place.max_guest))
        self.assertIn("max_guest", dir(pl))

    def test_price_by_night_is_public_class_attribute(self):
        """Test that Place price_by_night is a public int class attribute."""
        pl = Place()
        self.assertEqual(int, type(Place.price_by_night))
        self.assertIn("price_by_night", dir(pl))

    def test_latitude_is_public_class_attribute(self):
        """Test that Place latitude is a public float class attribute."""
        pl = Place()
        self.assertEqual(float, type(Place.latitude))
        self.assertIn("latitude", dir(pl))

    def test_longitude_is_public_class_attribute(self):
        """Test that Place longitude is a public float class attribute."""
        pl = Place()
        self.assertEqual(float, type(Place.longitude))
        self.assertIn("longitude", dir(pl))

    def test_amenity_ids_is_public_class_attribute(self):
        """Test that Place amenity_ids is a public list class attribute."""
        pl = Place()
        self.assertEqual(list, type(Place.amenity_ids))
        self.assertIn("amenity_ids", dir(pl))

    def test_two_places_unique_ids(self):
        """Test that two Place instances have different ids."""
        pl1 = Place()
        pl2 = Place()
        self.assertNotEqual(pl1.id, pl2.id)

    def test_instantiation_with_kwargs(self):
        """Test Place instantiation with keyword arguments."""
        dt = datetime.now()
        dt_iso = dt.isoformat()
        pl = Place(id="345", created_at=dt_iso, updated_at=dt_iso)
        self.assertEqual(pl.id, "345")
        self.assertEqual(pl.created_at, dt)
        self.assertEqual(pl.updated_at, dt)


class TestPlace_save(unittest.TestCase):
    """Unittests for testing save method of the Place class."""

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
        pl = Place()
        sleep(0.05)
        first_updated_at = pl.updated_at
        pl.save()
        self.assertLess(first_updated_at, pl.updated_at)

    def test_save_updates_file(self):
        """Test that save writes the Place to the JSON file."""
        pl = Place()
        pl.save()
        plid = "Place." + pl.id
        with open("file.json", "r") as f:
            self.assertIn(plid, f.read())


class TestPlace_to_dict(unittest.TestCase):
    """Unittests for testing to_dict method of the Place class."""

    def test_to_dict_type(self):
        """Test that to_dict returns a dictionary."""
        self.assertTrue(dict, type(Place().to_dict()))

    def test_to_dict_contains_correct_keys(self):
        """Test that to_dict contains the expected keys."""
        pl = Place()
        self.assertIn("id", pl.to_dict())
        self.assertIn("created_at", pl.to_dict())
        self.assertIn("updated_at", pl.to_dict())
        self.assertIn("__class__", pl.to_dict())

    def test_to_dict_class_name(self):
        """Test that to_dict contains the correct class name."""
        pl = Place()
        self.assertEqual("Place", pl.to_dict()["__class__"])


if __name__ == "__main__":
    unittest.main()
