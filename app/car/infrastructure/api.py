"""FastAPI router for Car endpoints."""

from fastapi import APIRouter, Depends, HTTPException, status

from app.car.application.car_creator import CarCreator
from app.car.application.car_finder import CarFinder
from app.car.application.car_lister import CarLister
from app.car.domain.model import Car
from app.shared.auth import get_current_user
from app.shared.dependencies import get_car_creator, get_car_finder, get_car_lister

router = APIRouter(prefix="/cars", tags=["cars"])


@router.get("/", response_model=list[Car])
def list_cars(
    car_lister: CarLister = Depends(get_car_lister),
    _: str = Depends(get_current_user),
) -> list[Car]:
    """List all cars."""
    return car_lister.execute()


@router.get("/{car_id}", response_model=Car)
def get_car(
    car_id: int,
    car_finder: CarFinder = Depends(get_car_finder),
    _: str = Depends(get_current_user),
) -> Car:
    """Retrieve a single car by id."""
    car = car_finder.execute(car_id)
    if car is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Car not found")
    return car


@router.post("/", response_model=Car, status_code=status.HTTP_201_CREATED)
def create_car(
    car: Car,
    car_creator: CarCreator = Depends(get_car_creator),
    _: str = Depends(get_current_user),
) -> Car:
    """Create a new car."""
    return car_creator.execute(car)
