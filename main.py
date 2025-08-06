from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Todo(BaseModel):
    id: int
    task: str
    description: str = None
    done: bool = False

todolist: List[Todo] = []

@app.get("/startup")
def read_root():
    return {"message": "Welcome to the Todo API"}

@app.get("/todos", response_model=List[Todo])
def get_todos():
    return todolist

@app.post("/todos", response_model=Todo)
def create_todo(todo: Todo):
    todolist.append(todo)
    return todo

@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, todo: Todo):
    for index, existing_todo in enumerate(todolist):
        if existing_todo.id == todo_id:
            todolist[index] = todo
            return todo

@app.delete("/todos/{todo_id}", response_model=Todo)
def delete_todo(todo_id: int):
    for index, existing_todo in enumerate(todolist):
        if existing_todo.id == todo_id:
            return todolist.pop(index)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


