from fastapi import FastAPI, Depends, HTTPException
from schemas import  TodoGetScheama, TodoCreateSchema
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



@app.post("/todos", response_model= TodoGetScheama)
def createTodo(todo : TodoCreateSchema, db : Session = Depends(get_db)) :
    db_todo = TodoModel(**todo.dict())
    db.add(db_todo) 
    db.commit()
    db.refresh(db_todo)
    return db_todo

@app.get("/todos", response_model=list[TodoGetScheama])
def getAllTodos(db: Session = Depends(get_db)):
    todos = db.query(TodoModel).all()
    return todos if todos else []  #Return todos if it has data, otherwise return an empty list. - Ternary Operator


@app.get("/todos/{todo_id}", response_model= TodoGetScheama)
def getTodoById(todo_id : int, db: Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise  HTTPException(status_code= 404, detail= "Todo Not Found")
    return todo


@app.put("/todos/{todo_id}", response_model= TodoGetScheama)
def updateTodoById(todo_id : int, updated : TodoCreateSchema ,db:Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code= 404, detail= "Todo Not Found")
    
    for key, value in updated.dict().items():
        setattr(todo, key, value)
        db.commit()
        db.refresh(todo)
        return todo
    
@app.delete("/todos/{todo_id}")  
def deleteTodoById(todo_id : int, db: Session = Depends(get_db)) :
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=400, detail="Todo Not Found")
    db.delete(todo)
    db.commit()
    return { "message" : "Todo Deleted Sucessfully"}

    

         