"""Use case: create a new Car."""

from app.car.domain.model import Car
from app.car.domain.repository import CarRepository


class CarCreator:
    """Application service responsible for creating a Car."""

    def __init__(self, repository: CarRepository) -> None:
        self._repository = repository

    def execute(self, car: Car) -> Car:
        """Create and persist a new car."""
        return self._repository.create(car)
