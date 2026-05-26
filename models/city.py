#!/usr/bin/python3
"""This module defines the City class for the AirBnB clone project."""
from models.base_model import BaseModel


class City(BaseModel):
    """City class that inherits from BaseModel.

    Attributes:
        state_id (str): The State.id this city belongs to.
        name (str): The name of the city.
    """

    state_id = ""
    name = ""
