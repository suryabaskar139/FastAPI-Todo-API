from pydantic import BaseModel

#pydantic libray for validation in fast api

class TodoBase(BaseModel):  #Base Model validation
    title : str
    description : str | None = None
    completed : bool = False

#Create todo  schema   

class TodoCreateSchema(TodoBase): #Here referring same Base Model validation, so declared pass
    pass


#Response schema

class TodoGetScheama(TodoBase): #Here referring same Base Model validation with additional id validation
    id : int
    class Config:
        orm_mode = True # It converts ORM object into json data


