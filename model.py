from Database import base
from sqlalchemy import Column,Integer,VARCHAR



class Employee(base):
    __tablename__="EmployeeDetails"
    ID=Column(Integer,primary_key=True,index=True)
    NAME=Column(VARCHAR(50))
    WORK=Column(VARCHAR(50))
