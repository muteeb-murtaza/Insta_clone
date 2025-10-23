from fastapi import FastAPI
from .routers import posts
import uvicorn  


app = FastAPI(title="InstaClone API (Beginner Friendly)")


app.include_router(posts.router)


if __name__ == "__main__":

    uvicorn.run("insta_clone_api.main:app", host="127.0.0.1", port=8000, reload=True)
