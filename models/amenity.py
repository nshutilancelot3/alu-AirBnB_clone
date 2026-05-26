#!/usr/bin/python3
"""This module defines the Amenity class for the AirBnB clone project."""
from models.base_model import BaseModel


class Amenity(BaseModel):
    """Amenity class that inherits from BaseModel.

    Attributes:
        name (str): The name of the amenity.
    """

    name = ""
