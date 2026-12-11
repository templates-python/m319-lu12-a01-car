"""Provides the dataclass Car."""

from dataclasses import dataclass


@dataclass
class Car:
    """
    A car with brand, model and year of construction.

    Attributes
    ----------
    brand : str
        the brand of the car
    model : str
        the model of the car
    construction : int
        the year of construction
    """
    brand: str
    model: str
    construction: int
