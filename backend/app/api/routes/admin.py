from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_roles
from app.core.security import get_password_hash
from app.db.session import get_db
from app.models.algorithm import Algorithm
from app.models.comment import Comment
from app.models.user import User, UserRole
from app.schemas.admin import AdminStats
from app.schemas.algorithm import AlgorithmCreate, AlgorithmDetail, AlgorithmUpdate
from app.schemas.user import ModeratorCreate, UserOut


router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/users", response_model=List[UserOut])
def list_users(
    role: Optional[UserRole] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.admin, UserRole.moderator])),
) -> List[User]:
    query = select(User)
    if role:
        query = query.where(User.role == role)
    if current_user.role == UserRole.moderator:
        query = query.where(User.role != UserRole.admin)
    return list(db.execute(query).scalars())


@router.post("/moderators", response_model=UserOut)
def create_moderator(
    payload: ModeratorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.admin])),
) -> User:
    existing = db.execute(select(User).where(User.email == payload.email)).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    moderator = User(
        role=UserRole.moderator,
        name=payload.name,
        lastname=payload.lastname,
        email=payload.email,
        hashed_password=get_password_hash(payload.password),
        job=payload.job,
        job_experience=payload.job_experience,
        gender=payload.gender,
    )
    db.add(moderator)
    db.commit()
    db.refresh(moderator)
    return moderator


@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.admin, UserRole.moderator])),
):
    target = db.get(User, user_id)
    if not target:
        raise HTTPException(status_code=404, detail="User not found")

    if current_user.role == UserRole.moderator and target.role == UserRole.admin:
        raise HTTPException(status_code=403, detail="Cannot delete admin user")

    db.execute(delete(User).where(User.id == user_id))
    db.commit()
    return {"deleted": True}


@router.get("/stats", response_model=AdminStats)
def get_stats(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.admin, UserRole.moderator])),
) -> AdminStats:
    users_total = db.execute(select(func.count(User.id))).scalar_one()
    users_admin = db.execute(
        select(func.count(User.id)).where(User.role == UserRole.admin)
    ).scalar_one()
    users_moderator = db.execute(
        select(func.count(User.id)).where(User.role == UserRole.moderator)
    ).scalar_one()
    users_user = db.execute(
        select(func.count(User.id)).where(User.role == UserRole.user)
    ).scalar_one()
    algorithms_total = db.execute(select(func.count(Algorithm.id))).scalar_one()
    comments_total = db.execute(select(func.count(Comment.id))).scalar_one()
    total_views = db.execute(select(func.coalesce(func.sum(Algorithm.view_count), 0))).scalar_one()

    return AdminStats(
        users_total=users_total,
        users_admin=users_admin,
        users_moderator=users_moderator,
        users_user=users_user,
        algorithms_total=algorithms_total,
        comments_total=comments_total,
        total_views=total_views,
    )


@router.post("/algorithms", response_model=AlgorithmDetail)
def create_algorithm(
    payload: AlgorithmCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.admin])),
) -> Algorithm:
    existing = db.execute(select(Algorithm).where(Algorithm.slug == payload.slug)).scalar_one_or_none()
    if existing:
        raise HTTPException(status_code=400, detail="Slug already exists")

    algorithm = Algorithm(**payload.model_dump())
    db.add(algorithm)
    db.commit()
    db.refresh(algorithm)
    return algorithm


@router.patch("/algorithms/{algorithm_id}", response_model=AlgorithmDetail)
def update_algorithm(
    algorithm_id: int,
    payload: AlgorithmUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.admin])),
) -> Algorithm:
    algorithm = db.get(Algorithm, algorithm_id)
    if not algorithm:
        raise HTTPException(status_code=404, detail="Algorithm not found")

    data = payload.model_dump(exclude_unset=True)
    for field, value in data.items():
        setattr(algorithm, field, value)

    db.add(algorithm)
    db.commit()
    db.refresh(algorithm)
    return algorithm


@router.delete("/algorithms/{algorithm_id}")
def delete_algorithm(
    algorithm_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles([UserRole.admin])),
):
    algorithm = db.get(Algorithm, algorithm_id)
    if not algorithm:
        raise HTTPException(status_code=404, detail="Algorithm not found")

    db.execute(delete(Algorithm).where(Algorithm.id == algorithm_id))
    db.commit()
    return {"deleted": True}
