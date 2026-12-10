# this import is used to avoid circular imports 
from typing import Optional
# importing FastAPI to create the app instance
from fastapi import FastAPI, HTTPException
from user import User, user, find_id

app = FastAPI()

@app.get("/")

def read_root():
    return {"Welcome ": " to my first real project"}

@app.get("/users")

def return_users():

    userList = []
    
    for user_obj in user:
        userList.append(user_obj.get_info())

    return userList

#even faster way to write the comprehension
# def fastestReturnOfUsers():
    
#     return [userobj.get_info for userobj in user]


@app.get("/users/{user_id}")

def user_by_id(user_id: int,):

    result = find_id(user, user_id)

    if result is None:
        raise HTTPException(status_code=404, detail="ID not found")
    
    return result.get_info()