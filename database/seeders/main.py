import os
import logging
import pandas as pd
from pathlib import Path
from sqlmodel import Session
from app.core.db import engine

from app.schemas.location import Location
from app.schemas.house import House

BASE_DIR = Path(os.path.dirname(__file__))

logging.basicConfig(
    filename=BASE_DIR / "log.txt",
    filemode="w",
    level=logging.ERROR,
)


def insert_locations(session):
    df = pd.read_csv(BASE_DIR / "locations.csv")

    for _, row in df.iterrows():
        row = row.to_dict()
        movement = Location(**row)
        session.add(movement)

    session.commit()


def insert_houses(session):
    df = pd.read_csv(BASE_DIR / "houses.csv")
    for _, row in df.iterrows():
        row = row.to_dict()
        record = House(**row)
        session.add(record)

    session.commit()


def seed():
    with Session(engine) as session:
        insert_locations(session)
        insert_houses(session)


if __name__ == "__main__":
    print("SQL seeding started.")
    seed()
    print("SQL seeding completed.")
