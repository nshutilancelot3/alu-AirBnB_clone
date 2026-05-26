#!/usr/bin/python3
"""This module defines the BaseModel class for the AirBnB clone project."""
import uuid
from datetime import datetime


class BaseModel:
    """BaseModel defines all common attributes and methods for other classes.

    Attributes:
        id (str): Unique identifier for each instance.
        created_at (datetime): Datetime when the instance was created.
        updated_at (datetime): Datetime when the instance was last updated.
    """

    def __init__(self, *args, **kwargs):
        """Initialize a new BaseModel instance.

        Args:
            *args: Unused positional arguments.
            **kwargs: Key/value pairs to set as instance attributes.
                      If provided, the instance is created from a dictionary.
                      Otherwise, a new instance with unique id is created.
        """
        time_format = "%Y-%m-%dT%H:%M:%S.%f"
        if kwargs:
            for key, value in kwargs.items():
                if key == "__class__":
                    continue
                if key in ("created_at", "updated_at"):
                    value = datetime.strptime(value, time_format)
                setattr(self, key, value)
        else:
            from models import storage
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = datetime.now()
            storage.new(self)

    def __str__(self):
        """Return a human-readable string representation of the instance."""
        return "[{}] ({}) {}".format(
            type(self).__name__, self.id, self.__dict__
        )

    def save(self):
        """Update updated_at with the current datetime and save to storage."""
        from models import storage
        self.updated_at = datetime.now()
        storage.save()

    def to_dict(self):
        """Return a dictionary representation of the instance.

        Returns:
            dict: A dictionary containing all instance attributes,
                  with created_at and updated_at as ISO format strings,
                  and a __class__ key with the class name.
        """
        obj_dict = self.__dict__.copy()
        obj_dict["__class__"] = type(self).__name__
        obj_dict["created_at"] = self.created_at.isoformat()
        obj_dict["updated_at"] = self.updated_at.isoformat()
        return obj_dict
