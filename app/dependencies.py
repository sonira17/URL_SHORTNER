# first implementing the postgres dependency 
from app.database.postgres import PostgresDB
from app.repositories.url_repository import URLRepository
from app.utils.shortcodegenerator import ShortCodeGenerator
from app.services.url_creation_service import URLCreationService
from app.cache.redis_cache import ConnectRedis
from app.workers.click_event_producer import ClickEventProducer
from app.services.click_track_service import ClickTrackService
from app.services.urlredirect_service import URLRedirectService
from fastapi import Depends 

db=PostgresDB()
redis_client=ConnectRedis()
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
   

# redis dependencies 
def get_redis():
    return redis_client.connection


def get_event_producer(redis_client=Depends(get_redis)):
    return ClickEventProducer(redis_client)

def get_click_track_service(event_producer = Depends(get_event_producer)):
    return ClickTrackService(event_producer)

def get_cache():
    return redis_client



def get_url_redirect_service(url_repo=Depends(get_url_repo), redis_client=Depends(get_cache) ,click_track_service=Depends(get_click_track_service) ):
    return URLRedirectService(url_repo, redis_client,click_track_service)
