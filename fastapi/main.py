from datetime import date
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

import db

app = FastAPI()

BASE_DIR = Path(__file__).parent


# ---------- your existing routes (unchanged) ----------

@app.get("/")
def read_root():
    return {"Hello": "SAO NYKA"}

@app.post("/")
def create_root(name: str , age: int):
    return {"Hello": name, "You are": {age} }


# ---------- visitor search page ----------

@app.get("/search")
def search_page():
    return FileResponse(BASE_DIR / "search.html")


# ---------- internship posts ----------

class Post(BaseModel):
    title: str
    company: str
    location: str
    field: str
    description: Optional[str] = None
    deadline: Optional[date] = None


# show all internships, or search by a word: /posts?search=network
@app.get("/posts")
async def list_posts(search: Optional[str] = None):
    rows = await db.read_posts(search)
    return [dict(row) for row in rows]


# read one internship
@app.get("/posts/{id}")
async def get_post(id: int):
    row = await db.read_post(id)
    if row is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return dict(row)


# add an internship
@app.post("/posts", status_code=201)
async def add_post(post: Post):
    await db.create_post(
        post.title,
        post.company,
        post.location,
        post.field,
        post.description,
        post.deadline,
    )
    return {"message": "Post created"}


# edit an internship
@app.put("/posts/{id}")
async def edit_post(id: int, post: Post):
    if await db.read_post(id) is None:
        raise HTTPException(status_code=404, detail="Post not found")
    await db.update_post(
        id,
        post.title,
        post.company,
        post.location,
        post.field,
        post.description,
        post.deadline,
    )
    return {"message": "Post updated"}


# delete an internship
@app.delete("/posts/{id}")
async def remove_post(id: int):
    if await db.read_post(id) is None:
        raise HTTPException(status_code=404, detail="Post not found")
    await db.delete_post(id)
    return {"message": "Post deleted"}