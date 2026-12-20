from database import Session
from models import User


if __name__ == "__main__":

    with Session() as session:
        user_obj = User(id=2, first_name="assel", last_name ="al zouabi"
                    , email= "asssel2@gmail.com", age= 22, address= "köttershöhe 21", color= "yellow")

        session.add(user_obj)
        session.commit()



