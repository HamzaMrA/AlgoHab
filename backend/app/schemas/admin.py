from pydantic import BaseModel


class AdminStats(BaseModel):
    users_total: int
    users_admin: int
    users_moderator: int
    users_user: int
    algorithms_total: int
    comments_total: int
    total_views: int
