from datetime import datetime, timedelta, timezone
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import desc, func, or_, select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_optional_user
from app.core.config import settings
from app.db.session import get_db
from app.models.activity import PointsEvent, PointsEventType, UserAlgorithmView, UserCodeCopy
from app.models.algorithm import Algorithm
from app.models.comment import Comment
from app.models.user import User
from app.schemas.algorithm import AlgorithmDetail, AlgorithmList
from app.schemas.comment import CommentCreate, CommentOut, CommentUser


router = APIRouter(prefix="/algorithms", tags=["algorithms"])


@router.get("", response_model=List[AlgorithmList])
def list_algorithms(
    q: Optional[str] = None,
    sort: Optional[str] = None,
    limit: int = 30,
    offset: int = 0,
    db: Session = Depends(get_db),
) -> List[Algorithm]:
    query = select(Algorithm)
    if q:
        like = f"%{q}%"
        query = query.where(or_(Algorithm.title.ilike(like), Algorithm.summary.ilike(like)))

    if sort == "views":
        query = query.order_by(desc(Algorithm.view_count))
    elif sort == "az":
        query = query.order_by(Algorithm.title.asc())
    else:
        query = query.order_by(desc(Algorithm.created_at))

    query = query.offset(offset).limit(limit)
    return list(db.execute(query).scalars())


@router.get("/{slug}", response_model=AlgorithmDetail)
def get_algorithm(slug: str, db: Session = Depends(get_db)) -> Algorithm:
    algorithm = db.execute(select(Algorithm).where(Algorithm.slug == slug)).scalar_one_or_none()
    if not algorithm:
        raise HTTPException(status_code=404, detail="Algorithm not found")
    return algorithm


@router.post("/{slug}/view")
def view_algorithm(
    slug: str,
    db: Session = Depends(get_db),
    current_user: Optional[User] = Depends(get_optional_user),
):
    algorithm = db.execute(select(Algorithm).where(Algorithm.slug == slug)).scalar_one_or_none()
    if not algorithm:
        raise HTTPException(status_code=404, detail="Algorithm not found")

    algorithm.view_count += 1
    points_awarded = 0
    current_points = None

    if current_user:
        now = datetime.now(timezone.utc)
        view_record = db.execute(
            select(UserAlgorithmView).where(
                UserAlgorithmView.user_id == current_user.id,
                UserAlgorithmView.algorithm_id == algorithm.id,
            )
        ).scalar_one_or_none()

        should_award = False
        if view_record:
            if now - view_record.last_view_at >= timedelta(hours=24):
                should_award = True
            view_record.last_view_at = now
        else:
            view_record = UserAlgorithmView(
                user_id=current_user.id,
                algorithm_id=algorithm.id,
                last_view_at=now,
            )
            db.add(view_record)
            should_award = True

        if should_award:
            points_awarded = settings.ap_view_points
            current_user.ap_points += points_awarded
            db.add(
                PointsEvent(
                    user_id=current_user.id,
                    algorithm_id=algorithm.id,
                    event_type=PointsEventType.view,
                    points=points_awarded,
                )
            )
        current_points = current_user.ap_points

    db.add(algorithm)
    if current_user:
        db.add(current_user)
    db.commit()

    return {
        "view_count": algorithm.view_count,
        "points_awarded": points_awarded,
        "current_points": current_points,
    }


@router.post("/{slug}/copy")
def copy_code(
    slug: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    algorithm = db.execute(select(Algorithm).where(Algorithm.slug == slug)).scalar_one_or_none()
    if not algorithm:
        raise HTTPException(status_code=404, detail="Algorithm not found")

    now = datetime.now(timezone.utc)
    copy_record = db.execute(
        select(UserCodeCopy).where(UserCodeCopy.user_id == current_user.id)
    ).scalar_one_or_none()

    points_awarded = 0
    if not copy_record:
        copy_record = UserCodeCopy(user_id=current_user.id, last_copy_at=now)
        db.add(copy_record)
        points_awarded = settings.ap_copy_points
    else:
        if now - copy_record.last_copy_at >= timedelta(hours=24):
            copy_record.last_copy_at = now
            points_awarded = settings.ap_copy_points

    if points_awarded:
        current_user.ap_points += points_awarded
        db.add(
            PointsEvent(
                user_id=current_user.id,
                algorithm_id=algorithm.id,
                event_type=PointsEventType.copy,
                points=points_awarded,
            )
        )

    db.add(current_user)
    db.commit()

    return {
        "points_awarded": points_awarded,
        "current_points": current_user.ap_points,
    }


@router.get("/{slug}/comments", response_model=List[CommentOut])
def list_comments(slug: str, db: Session = Depends(get_db)) -> List[CommentOut]:
    algorithm = db.execute(select(Algorithm).where(Algorithm.slug == slug)).scalar_one_or_none()
    if not algorithm:
        raise HTTPException(status_code=404, detail="Algorithm not found")

    rows = db.execute(
        select(Comment, User)
        .join(User, Comment.user_id == User.id)
        .where(Comment.algorithm_id == algorithm.id)
        .order_by(Comment.created_at.desc())
    ).all()

    results: List[CommentOut] = []
    for comment, user in rows:
        results.append(
            CommentOut(
                id=comment.id,
                content=comment.content,
                created_at=comment.created_at,
                user=CommentUser(id=user.id, name=user.name, lastname=user.lastname),
            )
        )
    return results


@router.post("/{slug}/comments", response_model=CommentOut)
def create_comment(
    slug: str,
    payload: CommentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> CommentOut:
    algorithm = db.execute(select(Algorithm).where(Algorithm.slug == slug)).scalar_one_or_none()
    if not algorithm:
        raise HTTPException(status_code=404, detail="Algorithm not found")

    if current_user.ap_points < settings.comment_min_points:
        raise HTTPException(status_code=403, detail="Not enough AP to comment")

    comment = Comment(
        user_id=current_user.id,
        algorithm_id=algorithm.id,
        content=payload.content,
    )
    db.add(comment)
    db.commit()
    db.refresh(comment)

    return CommentOut(
        id=comment.id,
        content=comment.content,
        created_at=comment.created_at,
        user=CommentUser(id=current_user.id, name=current_user.name, lastname=current_user.lastname),
    )
