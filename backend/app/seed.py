from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.algorithm import Algorithm
from app.seed_data import ALGORITHMS


def seed_algorithms(db: Session) -> None:
    existing = db.execute(select(Algorithm).limit(1)).scalar_one_or_none()
    if existing:
        return

    for item in ALGORITHMS:
        db.add(Algorithm(**item))
    db.commit()
