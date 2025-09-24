import asyncio
import asyncpg
from fastapi import FastAPI
from pydantic import BaseModel

  

app = FastAPI()

@app.post("/projects")
def create_project():
    # projects.create() 
    return {"response": "project has been created successfully."}

@app.get("/projects/{project_id}")
def get_project_by_id(project_id: str):
    # projects.read(project_id)
    return {"project": project} 

@app.put("/projects/{project_id}")
    # update project in db: e.g: project.update()
def update_project_by_id(project_id: str):
    return {"response": f"project {project_id} has been updated successfully." }

@app.delete("/projects/{project_id}")
def delete_project_by_id(project_id: str):
    # delete project
    return {"response": f"project {project_id} has been deleted successfully." }

@app.post(f"/projects/{project_id}/tasks/")
def create_project_tasks(project_id: str):
    # find project, if exists, store in a variable
    # if variable does not exist, return error
    # if project exists, create task
    return {"response": "task has been created succesfully."}
    
@app.get("/projects/{project_id}/tasks/")
def get_project_tasks(project_id: str):
    # get project, if does not exist, return error, if exist, store in a variable
    # use the project to query all tasks.
    return {"response": {
        "project_name": "",
        "tasks": []
    }}
    
@app.put("/tasks/{task_id}")
def update_task(task_id: str):
    # find task and update it.
    return {"response": "Task has been updated successfully."}

@app.delete("/tasks/{task_id}")
def delete_task(task_id):
    #delete task in db
        return {"response": "Task has been deleted successfully."}   
    
    
    
async def main():
    # Establish a connection to an existing database named "test"
    # as a "postgres" user.
    conn = await asyncpg.connect('postgresql://postgres@localhost/test')


    






    

