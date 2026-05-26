#!/usr/bin/python3
"""This module defines the State class for the AirBnB clone project."""
from models.base_model import BaseModel


class State(BaseModel):
    """State class that inherits from BaseModel.

    Attributes:
        name (str): The name of the state.
    """

    name = ""
