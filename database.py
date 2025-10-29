from sqlalchemy import create_engine; 
#create_engine - to connect our python app and db
from sqlalchemy.orm import sessionmaker, declarative_base;  
#session maker - it creates session and talk to database
#declartive_base - it base class of ORM models - ORM models combine and work with this class
from dotenv import load_dotenv;
#load_dotenv - we can access .env file via os;
import os;
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine,autoflush=False)
Base = declarative_base()