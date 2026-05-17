from fastapi import APIRouter

from data import posts, users
from models import NewPost

router = APIRouter(prefix="/posts")


@router.get("")
def get_posts():
    return posts


@router.get("/{id}")
def get_post(id: int):
    for post in posts:
        if post["id"] == id:
            return post
        
    return {
        "status": "error",
        "error": "post not found"
    }


@router.post("")
def add_post(data: NewPost):

    user_found = False

    for user in users:
        if user.get("id") == data.user_id:
            user_found = True
            break

    if not user_found:
        return {
            "status": "error",
            "error": "user not found"
        }
    
    new_post = {
        "id": len(posts) + 1,
        "title": data.title,
        "user_id": data.user_id
    }

    posts.append(new_post)

    return new_post