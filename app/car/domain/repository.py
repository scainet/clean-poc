"""Repository abstraction for the Car domain."""

from typing import Protocol

from app.car.domain.model import Car


class CarRepository(Protocol):
    """Protocol that defines the contract for Car persistence."""

    def find_all(self) -> list[Car]:
        """Return all stored cars."""
        ...

    def find_by_id(self, car_id: int) -> Car | None:
        """Return a car by its identifier, or None if not found."""
        ...

    def create(self, car: Car) -> Car:
        """Persist a new car and return it with an assigned identifier."""
        ...
