# SQLite database URL
# create_engine
# SessionLocal
# Base = declarative_base()
# “How do we connect to the database?

# This file must ONLY:
# Create DATABASE_URL
# Create engine
# Create SessionLocal
# Create Base
# Create get_db dependency


#SQLAlchemy is the translator between Python and PostgreSQL.
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
   
DATABASE_URL = "postgresql+psycopg2://postgres:2022026@localhost:5432/todo_app"

engine = create_engine(DATABASE_URL)  #how we contact the database
# create_engine- Creates connection to PostgreSQL.
#sessonmaker is a factory for creating new Session objects.
SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)

#Base- All models (User, Task) will inherit from this.
Base=declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()