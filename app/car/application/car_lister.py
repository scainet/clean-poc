"""Use case: list all Cars."""

from app.car.domain.model import Car
from app.car.domain.repository import CarRepository


class CarLister:
    """Application service responsible for listing all Cars."""

    def __init__(self, repository: CarRepository) -> None:
        self._repository = repository

    def execute(self) -> list[Car]:
        """Return every stored car."""
        return self._repository.find_all()
