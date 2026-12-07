from pydantic import BaseModel 
from datetime import datetime 
from typing import Optional


class RequestShortURL(BaseModel):
    long_url : str 
    expires_at : Optional[datetime]=None


class ResponseShortURL(BaseModel):
    id : int 
    short_code : str 
    long_url : str
    created_at : datetime
    expires_at : Optional[datetime]=None
    model_config = {"from_attributes": True}

class ResponseClickCount(BaseModel):
    click_count: int
    short_code : str

