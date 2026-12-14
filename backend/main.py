# this import is used to avoid circular imports 
from typing import Optional
# importing FastAPI to create the app instance
from fastapi import FastAPI, HTTPException
from user import User, user, find_id
from schemas import UserCreate, UserUpdateAddress
import requests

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



@app.post("/users")

def create_user(user_data : UserCreate):

    data_store = User(user_data.id,user_data.first_name,
                            user_data.last_name,user_data.email,
                            user_data.age,user_data.address,user_data.color)
    user.append(data_store)
    
    return data_store.get_info()



#call the user id we needd 
@app.patch("/users/{user_id}")
#function needs to know the id of the user and address for change
def New_address(user_id : int, address : UserUpdateAddress):

    userID = find_id(user,user_id)

    if userID is None:
        raise HTTPException(status_code=404, detail="id not found")

    userID.update_address(address.address)

    return userID.get_info()
