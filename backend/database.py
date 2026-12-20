from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

engine =  create_engine(os.environ["DATABASE_URL"])

Session = sessionmaker(autocommit= False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db =Session()
    try:
        yield db
    finally:
        db.close()

if __name__ == "__main__":

    try:
        with engine.connect() as conn:
            result= conn.execute(text("SELECT 1")).scalar_one()
            print("connected", result)
    except OperationalError as e:
        print(f"connection failed:{e}")