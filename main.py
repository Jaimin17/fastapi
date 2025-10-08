from typing import Optional

import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def index():
    return {"Hello": "World"}


class Blog(BaseModel):
    title: str
    content: str
    published: Optional[bool] = True


@app.post("/blog/create")
def create_blog(blog: Blog):
    return {"status": True,
            "blog": {
                "title": blog.title,
                "content": blog.content,
                "published": blog.published
            }}

@app.get("/blog/list")
def blog_list(limit: int = 10, published: bool = True, sort: Optional[str] = None):
    if published:
        return {"data": f"{limit} published blogs from db."}
    else:
        return {"data": f"{limit} blogs from db."}

# This is only work if we write this above "/blog/id", otherwise it is unreachable.
@app.get("/blog/unpublished")
def blog_unpublished():
    return {"data": ["unpublished blog1", "unpublished blog2"]}


@app.get("/blog/{id}")
def blog_detail(id: int):
    return {"data": {
        "blog_id": id,
        "title": "Blog"
    }}

@app.get("/blog/{id}/comments")
def blog_comments(id: int, limit: int = 10):
    return {"data": {
        "id": id,
        "comment": f"{limit} comments from db.",
        }
    }


# To change the port
# if __name__ == "__main__":
#     uvicorn.run(app, host="127.0.0.1", port=9000)