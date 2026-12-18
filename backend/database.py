from sqlalchemy import create_engine, Column, Integer, String, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import declarative_base, sessionmaker



engine = create_engine("postgresql+psycopg://postgres:1234@localhost:5432/user_management")

Session = sessionmaker(engine)
Base = declarative_base()

if __name__ == "__main__":

    try:
        with engine.connect() as conn:
            result= conn.execute(text("SELECT 1")).scalar_one()
            print("connected", result)
    except OperationalError as e:
        print(f"connection failed:{e}")

    