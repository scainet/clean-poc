"""Use case: find a Car by identifier."""

from app.car.domain.model import Car
from app.car.domain.repository import CarRepository


class CarFinder:
    """Application service responsible for finding a Car by id."""

    def __init__(self, repository: CarRepository) -> None:
        self._repository = repository

    def execute(self, car_id: int) -> Car | None:
        """Retrieve a car by its unique identifier."""
        return self._repository.find_by_id(car_id)
