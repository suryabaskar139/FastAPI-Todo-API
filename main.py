from fastapi import FastAPI, Depends
from schemas import Todo as TodoSchema, TodoCreateSchema
from sqlalchemy.orm import Session
from database import SessionLocal, Base, engine
from models import Todo as TodoModel
Base.metadata.create_all(bind = engine)

app = FastAPI() #Fast api main obj using this create routes, middlewares,  etc

#Dependency for DB Session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:  
        db.close()  

#POST - Create Todo

@app.post("/todos", response_model= TodoSchema)
def create(todo : TodoCreateSchema, db : Session = Depends(get_db)) :
    db_todo = TodoModel(**todo.dict())
    db.add(db_todo) 
    db.commit()
    db.refresh(db_todo)
    return db_todo

