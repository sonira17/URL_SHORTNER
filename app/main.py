from fastapi import FastAPI
from app.routes.url_routes import router as url_router 


app=FastAPI( title="URL Shortener",description="A scalable URL shortening service",version="1.0.0")

app.include_router(url_router)

