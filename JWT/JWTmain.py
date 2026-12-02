from fastapi import FastAPI,HTTPException,status,Depends
from JWTdatabase import get_db
from sqlalchemy.orm import Session
from jose import jwt
from datetime import timedelta,datetime
import JWThashing,JWTpadanticmodels,JWTtable
from fastapi.security import OAuth2PasswordRequestForm,OAuth2PasswordBearer
from jose import JWTError






SECERTEKEY="gAyd9sHJw7xeXpEb3A0Fo88kJVmNwyZSjftCtG36-ZB6RNPjuIXn5IauUYr_"
ALGORITHIM="HS256"
ACESSTOKENEXPIER=30


# Creation of JWT TOKEN
def generatetoken(data:dict):
    new_data=data.copy()
    expire=datetime.utcnow()+timedelta(minutes=ACESSTOKENEXPIER)
    new_data.update({'exp':expire})
    token_create=jwt.encode(new_data,SECERTEKEY,algorithm=ALGORITHIM)
    return token_create


app=FastAPI()



@app.post("/Signup")

def AddUserDeatils(userdetails:JWTpadanticmodels.CreateUser,DB:Session=Depends(get_db)):

    # fisrt to check the user is already exisist or not

    user_doc=DB.query(JWTtable.User).filter(JWTtable.User.NAME==userdetails.name).first()

    if user_doc:
        raise HTTPException(status_code=400,detail="USER ALREADY REGISTER")


    # if the user is first Hash the pass word
    hashpasswod=JWThashing.hashpassword(userdetails.passord)

    # Add the Data to the database
    new_user=JWTtable.User(
        NAME=userdetails.name,
        EMAIADDRESS=userdetails.email,
        HASHPASSWORD=hashpasswod,
        ROLE=userdetails.role
    )

    DB.add(new_user)
    DB.commit()
    DB.refresh(new_user)

    return {"Id":new_user.ID,"NAME":new_user.NAME,"EMAIL":new_user.EMAIADDRESS,"role":new_user.ROLE}



@app.post("/Signin")

def login(Data:OAuth2PasswordRequestForm=Depends(),DB:Session=Depends(get_db)):

    user=DB.query(JWTtable.User).filter(JWTtable.User.NAME == Data.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="INVALID USERNAME")


    if not JWThashing.verify(Data.password,user.HASHPASSWORD):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="INVALID PASSWORD")


    tokendata={'sub':user.NAME,'role':user.ROLE}
    token=generatetoken(tokendata)
    return {
    "access_token": token,
    "token_type": "bearer"
    }

# this function is used to ckenh whether the token sent is valid of not and any fake token detection
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="Signin")
def get_current_user(token:str=Depends(oauth2_scheme)):
    credentail_Expecition=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="COULD NOT Valid THE CREDANTIONLA",
    headers={"WWW-Authenticate": "Bearer"})
    try:
        paylode=jwt.decode(token,SECERTEKEY,algorithms=[ALGORITHIM])
        username:str=paylode.get('sub')
        role:str=paylode.get('role')

        if username is None or role is None:
            raise credentail_Expecition

    except JWTError:
        raise credentail_Expecition


    return {"username":username,"role":role}




@app.get("/protected")
def protected_details(current_user:dict=Depends(get_current_user)):
    return {
    "Message": f"Profile of {current_user['username']} and role is {current_user['role']}"
}


def requiredroles(allowrdrole:list[str]):
    def checkrole(current_user:dict=Depends(get_current_user)):
        user_role=current_user.get("role")

        if user_role not in allowrdrole:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Not Enough perimision")

        return current_user
    return checkrole




@app.get("/Profile")
def profile(current_user:dict=Depends(requiredroles(["user","admin"]))):
   return {
    "Message": f"Profile of {current_user['username']} and role is {current_user['role']}"
    }



@app.get("/User/dasboard")
def profile(current_user:dict=Depends(requiredroles(["user"]))):
    return {
    "Message": f"Profile of {current_user['username']} and role is {current_user['role']}"
}



@app.get("/Admin/dasboard")
def profile(current_user:dict=Depends(requiredroles(["admin"]))):
    return {
    "Message": f"Profile of {current_user['username']} and role is {current_user['role']}"
}


