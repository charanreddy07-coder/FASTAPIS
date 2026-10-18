from fastapi import FastAPI,status
from BASEMODEL import Employee
from fastapi.exceptions import HTTPException

app=FastAPI()

listofemployee=[
    {
        "id":1,
        "name":"charanR",
        "work":"frentend"
    },
    {
            "id":2,
            "name":"kiran",
            "work":"backend"
    },
    {
            "id":3,
            "name":"shashank",
            "work":"gitandgithub"
    },
    {
            "id":4,
            "name":"gagan",
            "work":"senoirdeveloper"
    }
]


@app.get("/read")
def readdata():
    return  listofemployee

@app.get("/readid/{id}")
def findid(id:int):
    for emp in listofemployee:
        if emp["id"]==id:
            return "found Sucessfully"
    raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Not found")

@app.post("/create")
def add_empy(emp:Employee):
    newpro=emp.model_dump()
    listofemployee.append(newpro)
    return "Product Added Sucessfully"


@app.put("/AddData/{id}")
def update(id:int,updateemp:Employee):
    for emp in listofemployee:
        if emp["id"]==id:
            emp["name"]=updateemp.name
            emp["work"]=updateemp.work
            return "UpdateSucessfully"
  
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="the Empolyee Not found")


@app.delete("/delate/{id}")
def Delate(id:int):
    for emp in listofemployee:
        if emp["id"]==id:
            listofemployee.remove(emp)
            return "Delated Sucessfully"

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="the Employee not found")


    
            

       

