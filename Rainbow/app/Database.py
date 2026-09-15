from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import os 

load_dotenv()
SQLALCHEMY_DATABASE_URL = os.getenv("SQL_ALCHEMY_DATABASE_URL")
SQLALCHEMY_DATABASE_URL_ASYNC = os.getenv("SQL_ALCHEMY_DATABASE_URL_ASYNC")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
async_engine = create_async_engine(SQLALCHEMY_DATABASE_URL_ASYNC)
AsyncSessionLocal = async_sessionmaker(autocommit=False, autoflush=False, bind=async_engine)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

async def get_async_database_session():
    async with AsyncSessionLocal() as db:
        yield db

def get_database_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()