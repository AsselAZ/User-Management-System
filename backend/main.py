# this import is used to avoid circular imports 
from typing import Optional
# importing FastAPI to create the app instance
from fastapi import FastAPI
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

