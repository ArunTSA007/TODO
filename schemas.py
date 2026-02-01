from pydantic import BaseModel

class Todobase(BaseModel):
    title:str
    description:str | None=None
    completed:bool=False

class Todocreate(Todobase):
    pass

class Todo(Todobase):
    id:int
    class Config:
        orm_mode=True