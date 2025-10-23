from fastapi import Header, HTTPException
from . import database
from .schemas import User

def get_current_user(x_user_id: str = Header(None)):
    """
    Reads the X-User-ID header and returns the matching user.
    If the user doesn't exist, it raises an error.
    """
    if x_user_id is None:
        raise HTTPException(status_code=404, detail="X-User-ID header missing")

    try:
        user_id = int(x_user_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="User ID must be an integer")

    user = database.fake_users_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Return a proper User object (not just a dictionary)
    return User(**user)
