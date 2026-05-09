from fastapi import FastAPI
from app.routers import cron_router

app = FastAPI(title="Cron Parse API")

app.include_router(cron_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to Cron Parse API. Visit /docs for API documentation."}