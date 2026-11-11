from pydantic import BaseModel

class Emply(BaseModel):
    id:int
    name:str
    work:str