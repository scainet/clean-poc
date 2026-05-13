"""Domain model for the Car entity."""

from pydantic import BaseModel


class Car(BaseModel):
    """Represents a Car in the domain."""

    id: int | None = None
    brand: str
    model: str
    year: int
