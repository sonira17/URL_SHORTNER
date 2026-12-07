# first implementing the postgres dependency 
from app.database.postgres import PostgresDB
from app.repositories.url_repository import URLRepository
from app.utils.shortcodegenerator import ShortCodeGenerator
from app.services.url_creation_service import URLCreationService
from fastapi import Depends 

db=PostgresDB()
def get_db():
    session=db.SessionLocal()
    try :
        yield session 
    finally:
        session.close()
        

# get the url repository 

def get_url_repo(db = Depends(get_db)):
    return URLRepository(db)

def get_generator():
    return ShortCodeGenerator()

def get_url_creation_service(short_code_generator = Depends(get_generator), url_repo=Depends(get_url_repo)):
    return URLCreationService(short_code_generator,url_repo)
   