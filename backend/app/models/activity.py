import enum

from sqlalchemy import Column, DateTime, Enum, ForeignKey, Integer
from sqlalchemy.sql import func

from app.db.base import Base


class PointsEventType(str, enum.Enum):
    view = "view"
    copy = "copy"


class UserAlgorithmView(Base):
    __tablename__ = "user_algorithm_views"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    algorithm_id = Column(Integer, ForeignKey("algorithms.id"), nullable=False)
    last_view_at = Column(DateTime(timezone=True), nullable=False)


class UserCodeCopy(Base):
    __tablename__ = "user_code_copies"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    last_copy_at = Column(DateTime(timezone=True), nullable=False)


class PointsEvent(Base):
    __tablename__ = "points_events"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    algorithm_id = Column(Integer, ForeignKey("algorithms.id"))
    event_type = Column(Enum(PointsEventType), nullable=False)
    points = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
