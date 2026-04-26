from fastapi import FastAPI
from .routes import router # pastikan file routes.py

app = FastAPI()

app.include_router(router)

# endpoint test
@app.get("/")
def home():
    return {"message": "API aktif"}
