from pydantic import BaseModel


class PostCreate(BaseModel):
    text: str 


class Post(BaseModel):
    id: int
    text: str
    owner_id: int


class User(BaseModel):
    id: int
    username: str


class Like(BaseModel):
    user_id: int
    post_id: int


class CommentCreate(BaseModel):
    text: str

class Comment(BaseModel):
    id: int
    post_id: int
    user_id: int
    text: str
