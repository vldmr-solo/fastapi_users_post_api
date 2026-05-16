from pydantic import BaseModel

class UserData(BaseModel):
    name: str
    age: int

class NewPost(BaseModel):
    title: str
    user_id: int

