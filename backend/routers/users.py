from fastapi import  Depends, HTTPException, APIRouter
from database import get_db
from sqlalchemy.orm import Session
from models import User as UserModel
from schemas import UserCreate, UserUpdateAddress, UserUpdate
from sqlalchemy.exc import IntegrityError

router = APIRouter(prefix="/users", tags=["Users"])


#get

@router.get("")
def return_users(db: Session = Depends(get_db)):
    return db.query(UserModel).all()

@router.get("/{user_id}")
def user_by_id(user_id: int,db : Session = Depends(get_db)):
    user = db.get(UserModel, user_id)
    #improvment
    if user is None:
        raise HTTPException(status_code=404,detail="User Not found")
    return user


#post 

@router.post("",status_code=201)
def create_user(user_data : UserCreate, db : Session = Depends(get_db)):

    if db.get(UserModel, user_data.id) is not None:
        raise HTTPException(status_code=409,detail="Der Nutzer exisitert schon")
    #guard clause 
    new_user = UserModel(**user_data.model_dump()) 
    db.add(new_user)

    #we return create not user_data , because this is the user we saved and 
    # createdd and want to save and not user_ddata , because its the submittedddd object by the user
    try:
                   
        db.commit()

    except IntegrityError :
        db.rollback()
        raise HTTPException(status_code=409, detail="Fehler beim Erstellen des Benutzers. Bitte überprüfen Sie die Eingabedaten.")
    
    db.refresh(new_user)
    return new_user
    

#delete

@router.delete("/{user_id}",status_code=204)

def delete_user(user_id : int, db : Session = Depends(get_db)):
    existing_user  = db.get(UserModel,user_id)
#error if not foundd 
    if existing_user is None:
        raise HTTPException(status_code=404, detail="no User with this ID")

    db.delete(existing_user)
    db.commit()



#put

@router.put("/{user_id}")
def update_user(user_id:int,	user_data: UserUpdate,db: Session = Depends(get_db)):

    existing_user = db.get(UserModel, user_id)

    #raise error 
    if existing_user is  None:
        raise HTTPException(status_code=404,detail="Der Nutzer existiert nicht")
        # update all infos

    existing_user.first_name = 	user_data.first_name
    existing_user.last_name = 	user_data.last_name
    existing_user.email = 	user_data.email
    existing_user.age = 	user_data.age
    existing_user.address = 	user_data.address
    existing_user.color = 	user_data.color

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Fehler beim Aktualisieren des Benutzers. Bitte überprüfen Sie die Eingabedaten.")
    db.refresh(existing_user)
    # return
    return existing_user


#patch 

@router.patch("/{user_id}")
#function needs to know the id of the user and address for change
def New_address(user_id : int, address_data : UserUpdateAddress, db : Session = Depends(get_db)):
    #find user
    userID = db.get(UserModel, user_id)

    if userID is None:
        raise HTTPException(status_code=404, detail="id not found")

    userID.address = address_data.address
    db.commit()
    db.refresh(userID)
    return userID

