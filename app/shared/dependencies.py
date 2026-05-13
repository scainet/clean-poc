"""Dependency injection wiring for FastAPI Depends."""

import sqlite3

from fastapi import Depends

from app.car.application.car_creator import CarCreator
from app.car.application.car_finder import CarFinder
from app.car.application.car_lister import CarLister
from app.car.domain.repository import CarRepository
from app.car.infrastructure.sqlite_repository import SQLiteCarRepository
from app.shared.database import get_sql_database


def get_car_repository(db: sqlite3.Connection = Depends(get_sql_database)) -> CarRepository:
    """Provide a Car repository backed by the cached SQLite connection."""
    return SQLiteCarRepository(db)


def get_car_creator(repository: CarRepository = Depends(get_car_repository)) -> CarCreator:
    """Provide the CarCreator use case."""
    return CarCreator(repository)


def get_car_finder(repository: CarRepository = Depends(get_car_repository)) -> CarFinder:
    """Provide the CarFinder use case."""
    return CarFinder(repository)


def get_car_lister(repository: CarRepository = Depends(get_car_repository)) -> CarLister:
    """Provide the CarLister use case."""
    return CarLister(repository)
