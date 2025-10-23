from fastapi import APIRouter, Depends, HTTPException
from typing import List
from .. import database
from ..schemas import PostCreate, Post, User, CommentCreate, Comment
from ..dependencies import get_current_user

router = APIRouter(prefix="/posts", tags=["Posts"])


def get_next_post_id():
    """Finds the next available post ID."""
    if not database.fake_posts_db:
        return 1
    return max(p["id"] for p in database.fake_posts_db) + 1

def get_next_comment_id():
    """Finds the next available comment ID."""
    if not database.fake_comments_db:
        return 1
    return max(c["id"] for c in database.fake_comments_db) + 1

# --- Create a Post ---
@router.post("/", response_model=Post)
def create_post(post_data: PostCreate, current_user: User = Depends(get_current_user)):
    new_post = {
        "id": get_next_post_id(),
        "text": post_data.text,
        "owner_id": current_user.id
    }
    database.fake_posts_db.append(new_post)
    return new_post

# --- Get All Posts ---
@router.get("/", response_model=List[Post])
def get_all_posts():
    return database.fake_posts_db

# --- Delete a Post ---
@router.delete("/{post_id}")
def delete_post(post_id: int, current_user: User = Depends(get_current_user)):
    # Find the post
    post = next((p for p in database.fake_posts_db if p["id"] == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    # Check if the logged-in user owns the post
    if post["owner_id"] != current_user.id:
        raise HTTPException(status_code=403, detail="You can delete only your own posts")

    # Delete the post
    database.fake_posts_db.remove(post)
    return {"detail": f"Post {post_id} deleted successfully"}

# --- Like a Post ---
@router.post("/{post_id}/like")
def like_post(post_id: int, current_user: User = Depends(get_current_user)):
    post = next((p for p in database.fake_posts_db if p["id"] == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    # Prevent duplicate likes
    already_liked = any(
        l for l in database.fake_likes_db
        if l["post_id"] == post_id and l["user_id"] == current_user.id
    )
    if already_liked:
        return {"detail": "You already liked this post"}

    database.fake_likes_db.append({"user_id": current_user.id, "post_id": post_id})
    return {"detail": f"User {current_user.username} liked post {post_id}"}

# --- Comment on a Post ---
@router.post("/{post_id}/comment", response_model=Comment)
def comment_on_post(post_id: int, comment_data: CommentCreate, current_user: User = Depends(get_current_user)):
    post = next((p for p in database.fake_posts_db if p["id"] == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    new_comment = {
        "id": get_next_comment_id(),
        "post_id": post_id,
        "user_id": current_user.id,
        "text": comment_data.text
    }
    database.fake_comments_db.append(new_comment)
    return new_comment
