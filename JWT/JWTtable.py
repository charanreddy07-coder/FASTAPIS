from sqlalchemy import Column,String,Integer
from JWTdatabase import BASE


class User(BASE):

    __tablename__="USER"
    ID=Column(Integer,primary_key=True,index=True)
    NAME=Column(String(225),unique=True)
    EMAIADDRESS=Column(String(225),unique=True)
    HASHPASSWORD=Column(String(225))
    ROLE=Column(String(225))