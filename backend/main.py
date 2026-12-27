# this import is used to avoid circular imports 
from typing import Optional
# importing FastAPI to create the app instance
from fastapi import FastAPI, HTTPException, Depends
from user import User, user, find_id
from schemas import UserCreate, UserUpdateAddress, UserUpdate
from database import  get_db
from models import User as UserModel
from sqlalchemy.orm import Session

app = FastAPI()

@app.get("/")

def read_root():
    return {"Welcome ": " to my first real project"}

@app.get("/users")

def return_users(db : Session =Depends(get_db) ):
    return db.query(UserModel).all()
#even faster way to write the comprehension
# def fastestReturnOfUsers():
    
#     return [userobj.get_info for userobj in user]


@app.get("/users/{user_id}")

def user_by_id(user_id: int,db : Session = Depends(get_db)):

    #user = db.query(UserModel).filter(UserModel.id == user_id).first()
    #this is better threw sqlalchemy
    user = db.get(UserModel, user_id)
#improvment
    if user is None:
        raise HTTPException(status_code=404,detail="User Not found")
    return user




@app.post("/users",status_code=201)

def create_user(user_data : UserCreate, db : Session = Depends(get_db)):

    if db.get(UserModel, user_data.id) is not None:
        raise HTTPException(status_code=409,detail="Der Nutzer exisitert schon")
    else:
        #we return create not user_data , because this is the user we saved and 
        # createdd and want to save and not user_ddata , because its the submittedddd object by the user
        create = UserModel(**user_data.model_dump()) 
        db.add(create)
        db.commit()
        db.refresh(create)

    return create
    



#call the user id we needd 
@app.patch("/users/{user_id}")
#function needs to know the id of the user and address for change
def New_address(user_id : int, address : UserUpdateAddress):

    userID = find_id(user,user_id)

    if userID is None:
        raise HTTPException(status_code=404, detail="id not found")

    userID.update_address(address.address)

    return userID.get_info()


@app.delete("/users/{user_id}")

def delete_user(user_id : int):

# instance of found user
    deleted_user = find_id(user,user_id)
#error if not foundd 
    if deleted_user is None:
        raise HTTPException(status_code=404, detail="no User with this ID")

    #delete user
    user.remove(deleted_user)
    return deleted_user.get_info()


@app.put("/users/{user_id}")

def update_user(user_id:int,userUpdate: UserUpdate ):

    #find user 
    new_input = find_id(user, user_id)
    #raise error 
    if new_input is None:
        raise HTTPException(status_code=404, detail="No User with this ID found")
    # update all infos
    new_input.update_person(userUpdate.first_name,userUpdate.last_name,userUpdate.email,
                            userUpdate.age,userUpdate.address,userUpdate.color)
    # return
    return new_input.get_info()
