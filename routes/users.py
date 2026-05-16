from fastapi import APIRouter

from data import users
from models import UserData

router = APIRouter()


@router.get("/users")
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