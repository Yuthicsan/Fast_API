from typing import Optional
from random import randrange
from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel

app = FastAPI()


class Post(BaseModel):
    title : str
    content : Optional[str] = "111"
    published: bool = True

@app.get("/")
async def root():
    return {"message" : "hello world"}



@app.post("/posts")
def create_posts(post : Post):
    print(post)
    print(dict[post])
    return {"message" : post}



#@app.post("/createposts")
#def create_posts(payload : dict = Body(...)):
#    print(payload )
#    return {"new_post" : f"title: {payload['title']} contant: {payload['content']}"}




