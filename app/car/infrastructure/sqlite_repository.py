"""In-memory SQLite implementation of the Car repository."""

import sqlite3

from app.car.domain.model import Car
from app.car.domain.repository import CarRepository


class SQLiteCarRepository(CarRepository):
    """SQLite-backed repository for Car persistence."""

    def __init__(self, db: sqlite3.Connection) -> None:
        self._db = db
        self._ensure_table()

    def _ensure_table(self) -> None:
        self._db.execute(
            """
            CREATE TABLE IF NOT EXISTS cars (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                brand TEXT NOT NULL,
                model TEXT NOT NULL,
                year INTEGER NOT NULL
            )
            """
        )
        self._db.commit()

    def find_all(self) -> list[Car]:
        cursor = self._db.execute("SELECT id, brand, model, year FROM cars")
        rows = cursor.fetchall()
        return [Car(id=row["id"], brand=row["brand"], model=row["model"], year=row["year"]) for row in rows]

    def find_by_id(self, car_id: int) -> Car | None:
        cursor = self._db.execute(
            "SELECT id, brand, model, year FROM cars WHERE id = ?",
            (car_id,),
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return Car(id=row["id"], brand=row["brand"], model=row["model"], year=row["year"])

    def create(self, car: Car) -> Car:
        cursor = self._db.execute(
            "INSERT INTO cars (brand, model, year) VALUES (?, ?, ?)",
            (car.brand, car.model, car.year),
        )
        self._db.commit()
        return Car(id=cursor.lastrowid, brand=car.brand, model=car.model, year=car.year)
