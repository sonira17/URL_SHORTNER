# __init__() – Accept the database URL
# Create a SQLAlchemy engine.
# Create a session factory using sessionmaker.
# Implement connect().
# Implement disconnect()
from app.database.interfaces import ConnectDB
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase , sessionmaker 
from dotenv import load_dotenv 
import os 

load_dotenv()

class PostgresDB(ConnectDB):
    def __init__(self):
        self.db_url=os.getenv('DATABASE_URL')
        if not self.db_url:
            raise ValueError("Database URL is not configured")
        # engine is an object responsible for managing database connectivity and the connection pool
        self.engine=create_engine(self.db_url)
        #sessionmaker is a session factory that creates mutltiple database sessions.
        self.SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=self.engine)

    def connect(self):
        session=self.SessionLocal()
        try:
            yield session

        finally:
            session.close()


    def disconnect(self):
        self.engine.dispose()

        

# for testing only 

# if __name__ == "__main__":
#     db=PostgresDB()
#     session=db.connect()
#     print(session)