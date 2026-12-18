from sqlalchemy import  Column, Integer, String
from database import Base, engine

class User(Base):
    __tablename__= "users"
    id = Column(Integer,primary_key= True)
    first_name = Column(String(100),nullable= False)
    last_name = Column(String(100), nullable= False)
    email = Column(String(255),unique= True, nullable= False)
    age = Column(Integer,nullable= False)
    address = Column(String(255),nullable= False)
    color = Column(String(50),nullable= False)

if __name__ == "__main__":

    Base.metadata.create_all(engine)
    