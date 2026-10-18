from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
app=FastAPI()

@app.get("/")
def read():
    return{"Message":"MSD"}

@app.get("/data")
def greet():
    return {"Your name is ":"hcjco"}

@app.get("/data/{name}")  
def greet_name(name :str,age:Optional[int]=None):
    return {f"your name is {name} and your age is {age}"} 


class Student(BaseModel):
    name:str
    age:int


@app.post("/craete")
def createmodel(student:Student):
    return {"data Addend sucessfully"}