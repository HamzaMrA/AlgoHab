from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class AlgorithmList(BaseModel):
    id: int
    slug: str
    title: str
    category: str
    summary: str
    image_key: str
    view_count: int
    created_at: datetime

    class Config:
        from_attributes = True


class AlgorithmDetail(AlgorithmList):
    description: str
    use_cases: str
    pros_cons: str
    cpp_code: str


class AlgorithmCreate(BaseModel):
    slug: str
    title: str
    category: str
    summary: str
    description: str
    use_cases: str
    pros_cons: str
    cpp_code: str
    image_key: str


class AlgorithmUpdate(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    summary: Optional[str] = None
    description: Optional[str] = None
    use_cases: Optional[str] = None
    pros_cons: Optional[str] = None
    cpp_code: Optional[str] = None
    image_key: Optional[str] = None
