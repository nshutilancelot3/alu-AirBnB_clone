#!/usr/bin/python3
"""This module defines the Place class for the AirBnB clone project."""
from models.base_model import BaseModel


class Place(BaseModel):
    """Place class that inherits from BaseModel.

    Attributes:
        city_id (str): The City.id this place belongs to.
        user_id (str): The User.id who owns this place.
        name (str): The name of the place.
        description (str): Description of the place.
        number_rooms (int): Number of rooms in the place.
        number_bathrooms (int): Number of bathrooms in the place.
        max_guest (int): Maximum number of guests allowed.
        price_by_night (int): Price per night for the place.
        latitude (float): Latitude coordinate of the place.
        longitude (float): Longitude coordinate of the place.
        amenity_ids (list): List of Amenity.id linked to this place.
    """

    city_id = ""
    user_id = ""
    name = ""
    description = ""
    number_rooms = 0
    number_bathrooms = 0
    max_guest = 0
    price_by_night = 0
    latitude = 0.0
    longitude = 0.0
    amenity_ids = []
