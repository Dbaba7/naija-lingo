from fastapi import FastAPI
from naija_lingo_api.database import database
from naija_lingo_api.routers import search

app = FastAPI()

app.include_router(search.router, prefix="/api/v1/search", tags=["search"])


@app.get("/")
def read_root():
    return {"Naija-Lingo": "API"}


@app.on_event("startup")
async def startup_db_client():
    try:
        await database.command("ping")
        print("Connected to the MongoDB database!")
    except Exception as e:
        print(f"Error connecting to the MongoDB database: {e}")
