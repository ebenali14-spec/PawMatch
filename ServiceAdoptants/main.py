from fastapi import FastAPI
from database import Base, engine
import models
from routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Service Adoptants")
app.include_router(router, prefix="/service")

# uvicorn main:app --port 8001 --reload
