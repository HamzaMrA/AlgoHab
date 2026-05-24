from sqlalchemy import Column, DateTime, Integer, String, Text
from sqlalchemy.sql import func

from app.db.base import Base


class Algorithm(Base):
    __tablename__ = "algorithms"

    id = Column(Integer, primary_key=True)
    slug = Column(String(120), unique=True, index=True, nullable=False)
    title = Column(String(200), nullable=False)
    category = Column(String(120), nullable=False)
    summary = Column(String(280), nullable=False)
    description = Column(Text, nullable=False)
    use_cases = Column(Text, nullable=False)
    pros_cons = Column(Text, nullable=False)
    cpp_code = Column(Text, nullable=False)
    image_key = Column(String(120), nullable=False)
    view_count = Column(Integer, nullable=False, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
