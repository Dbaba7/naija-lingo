from fastapi import APIRouter, HTTPException, Depends
from typing import List
from motor.motor_asyncio import AsyncIOMotorCollection
from naija_lingo_api.database import database
from naija_lingo_api.models import Lingo

router = APIRouter()

async def get_lingo_collection() -> AsyncIOMotorCollection:
    return database.get_collection("lingo")

@router.get("/", response_model=List[Lingo])
async def search_term(term: str, lingo_collection: AsyncIOMotorCollection = Depends(get_lingo_collection)):
    results = await lingo_collection.find({"term": {"$regex": term, "$options": "i"}}).to_list(10)
    if not results:
        raise HTTPException(status_code=404, detail="No lingo found for the given term")
    return results
