# SQLAlchemy is a Python SQL toolkit and ORM. Instead of writing raw SQL strings everywhere or manually managing database connections, you can
# interact with databases using Python code, SQL expressions, or both.

# ORM is the python tool kit that let us match the python class  object with relational dbms rows and columns
# and that class is present in models.py
# sessionLocal creates a database session that let us connect with db and make changes or read changes wwithin that session

#1-to establish a successfull connection with db we ned three things
#1-Create engine method
#2-Session Maker method when calling this method we need to pass engine,autoCommit=False,autoflush=false 
#3-Calling the session local variable in which session maker is saved

#S4-What is yield db  explain itto me 

#5-Lastly we need to close the session


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:talal123@localhost:5432/fastapi_db"
# SQLALCHEMY_DATABASE_URL = "postgresql+psycopg://postgres:talal124@localhost:5432/postgres"
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Factory that creates individual database session instances
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()