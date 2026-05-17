from fastapi import APIRouter

from data import users, posts

router = APIRouter(prefix="/users")


@router.get("")
def get_users():
    return users
    

@router.get("/{id}")
def get_user(id: int):
    for user in users:
        if user["id"] == id:
            return user
        
    return {
        "status": "error",
        "error": "user not found"
    }


@router.get("/{id}/post")
def get_user_posts(id: int):
    result = []

    for post in posts:
        if post["user_id"] == id:
            result.append(post)

    return result