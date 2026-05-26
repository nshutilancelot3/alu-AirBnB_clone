#!/usr/bin/python3
"""This module contains unit tests for the State class."""
import unittest
import os
from datetime import datetime
from time import sleep
from models.state import State


class TestState_instantiation(unittest.TestCase):
    """Unittests for testing instantiation of the State class."""

    def test_no_args_instantiates(self):
        """Test that State instantiates with no arguments."""
        self.assertEqual(State, type(State()))

    def test_new_instance_stored_in_objects(self):
        """Test that a new State instance is stored in the storage objects."""
        from models import storage
        self.assertIn(State(), storage.all().values())

    def test_id_is_public_str(self):
        """Test that State id is a public string attribute."""
        self.assertEqual(str, type(State().id))

    def test_name_is_public_class_attribute(self):
        """Test that State name is a public string class attribute."""
        st = State()
        self.assertEqual(str, type(State.name))
        self.assertIn("name", dir(st))

    def test_two_states_unique_ids(self):
        """Test that two State instances have different ids."""
        st1 = State()
        st2 = State()
        self.assertNotEqual(st1.id, st2.id)

    def test_instantiation_with_kwargs(self):
        """Test State instantiation with keyword arguments."""
        dt = datetime.now()
        dt_iso = dt.isoformat()
        st = State(id="345", created_at=dt_iso, updated_at=dt_iso)
        self.assertEqual(st.id, "345")
        self.assertEqual(st.created_at, dt)
        self.assertEqual(st.updated_at, dt)


class TestState_save(unittest.TestCase):
    """Unittests for testing save method of the State class."""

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
        st = State()
        sleep(0.05)
        first_updated_at = st.updated_at
        st.save()
        self.assertLess(first_updated_at, st.updated_at)

    def test_save_updates_file(self):
        """Test that save writes the State to the JSON file."""
        st = State()
        st.save()
        stid = "State." + st.id
        with open("file.json", "r") as f:
            self.assertIn(stid, f.read())


class TestState_to_dict(unittest.TestCase):
    """Unittests for testing to_dict method of the State class."""

    def test_to_dict_type(self):
        """Test that to_dict returns a dictionary."""
        self.assertTrue(dict, type(State().to_dict()))

    def test_to_dict_contains_correct_keys(self):
        """Test that to_dict contains the expected keys."""
        st = State()
        self.assertIn("id", st.to_dict())
        self.assertIn("created_at", st.to_dict())
        self.assertIn("updated_at", st.to_dict())
        self.assertIn("__class__", st.to_dict())

    def test_to_dict_class_name(self):
        """Test that to_dict contains the correct class name."""
        st = State()
        self.assertEqual("State", st.to_dict()["__class__"])


if __name__ == "__main__":
    unittest.main()
