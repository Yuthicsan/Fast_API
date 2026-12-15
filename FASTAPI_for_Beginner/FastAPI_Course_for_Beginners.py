#MORDEN , FAST and HIGHPERFORMANCE web framework
from fastapi import FastAPI ,Path
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

# types of endpoints

#GET-get an info , POST- create something new , PUT- update , DELETE - delete something
students = {
    1: {
        "name" : "yuthicsan",
        "age" : 17,
        "class" : "year 12"
    }
}

@app.get("/")
def index():
    return {"name" : "first data"}


# TO RUN THE API IN COMMENT LINE 
#       uvicorn {file name}:app --reload



#path parameter
@app.get("/get-students/{student_id}")
def get_student(student_id:int = Path(description= "the id of the student you need to look" ,gt = 0 , le = 9)):
    return students[student_id]


#query parameter
@app.get("/get-by-name")
def get_name(* , name : Optional[str] = None , test : int):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"data" : "not found"}



#combining path and query parameter

@app.get("/get-by-name/{student_id}")
def get_name(* ,student_id:int , name : Optional[str] = None , test : int):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"data" : "not found"}




#request body and post parameter
class Student(BaseModel):
    name:str
    age:int
    year:str


@app.post("/create-student/{student_id}")
def create_student(student_id: int , student: Student):
    if student_id in students:
        return {"error" : "Allready exist"}
    students[student_id] = student
    return students[student_id]



#put method 

class Updatestudent(BaseModel):
    name:Optional[str] = None
    age:Optional[str] = None
    year:Optional[str] = None

@app.put("/update-student/{student_id}")
def update_student(student_id : int , student : Updatestudent):
    if student_id not in students:
        return {"error" : "student id not found"}

#    students[student_id] = student
#    return students[student_id]
    if student.name != None:
        students[student_id].name = student.name

    if student.age != None:
        students[student_id].age = student.age

    if student.year != None:
            students[student_id].year = student.year    
 
    return students[student_id]


# delete method

@app.delete("/delete-student/{student_id}")
def delete_student(student_id:int):
    if student_id not in students:
        return {"error" : "student does not exist"}

    del students[student_id]
    return {"message" : "deleted sucessfullly"}
