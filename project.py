from fastapi import FastAPI,Depends,status
from pyd import Emply
from Database import Engine,get_bd
from sqlalchemy.orm import Session
import model
from fastapi.exceptions import HTTPException


app=FastAPI()


@app.post("/ADDEmplyeeDetails")
def AddDetails(E:Emply,db:Session=Depends(get_bd)):
    newemp=model.Employee(ID=E.id,NAME=E.name,WORK=E.work)
    db.add(newemp)
    db.commit()
    db.refresh(newemp)
    return newemp


@app.get("/Empdetails")
def readempldeatils(db:Session=Depends(get_bd)):
    Empdetails=db.query(model.Employee).all()
    return Empdetails

@app.get("/Emp/{id}")
def getbyid(id:int,db:Session=Depends(get_bd)):
    Empdetails=db.query(model.Employee).all()
    for emp in Empdetails:
        if(emp.ID==id):
            return emp
    raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Not found")


@app.put("/UpdatetheDeatils/{id}")
def UpdatetheDeatils(id:int,upd:Emply,db:Session=Depends(get_bd)):
    Empdetails=db.query(model.Employee).all()
    for emp in Empdetails:
        if(emp.ID==id):
            emp.NAME=upd.name
            emp.WORK=upd.work
            db.commit()
            db.refresh(emp)
            return emp

    raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Not found")


@app.delete("/delEmpdetails/{id}")
def DelEmpdeatails(id:int,d:Session=Depends(get_bd)):
    Employees=d.query(model.Employee).all()
    for emp in Employees:
        if(emp.ID==id):
            d.delete(emp)
            d.commit()
            return "Sucessfully Delated"

    raise  HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="NOT FOUND")









