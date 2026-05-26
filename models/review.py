#!/usr/bin/python3
"""This module defines the Review class for the AirBnB clone project."""
from models.base_model import BaseModel


class Review(BaseModel):
    """Review class that inherits from BaseModel.

    Attributes:
        place_id (str): The Place.id this review belongs to.
        user_id (str): The User.id who wrote this review.
        text (str): The content of the review.
    """

    place_id = ""
    user_id = ""
    text = ""
