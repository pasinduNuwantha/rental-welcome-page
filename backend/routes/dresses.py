from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
from models.dress import Dress, DressCreate, DressUpdate
from services.dress_service import DressService
from motor.motor_asyncio import AsyncIOMotorDatabase
import os
from motor.motor_asyncio import AsyncIOMotorClient

# Create router
router = APIRouter(prefix="/dresses", tags=["dresses"])

# Database dependency
async def get_database():
    mongo_url = os.environ['MONGO_URL']
    client = AsyncIOMotorClient(mongo_url)
    db = client[os.environ['DB_NAME']]
    return db

async def get_dress_service():
    db = await get_database()
    return DressService(db)

@router.get("/", response_model=List[Dress])
async def get_all_dresses(
    featured: Optional[bool] = None,
    dress_service: DressService = Depends(get_dress_service)
):
    """Get all dresses, optionally filter by featured status"""
    try:
        dresses = await dress_service.get_all_dresses(is_featured=featured)
        return dresses
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching dresses: {str(e)}")

@router.get("/{dress_id}", response_model=Dress)
async def get_dress(
    dress_id: str,
    dress_service: DressService = Depends(get_dress_service)
):
    """Get a specific dress by ID"""
    try:
        dress = await dress_service.get_dress_by_id(dress_id)
        if not dress:
            raise HTTPException(status_code=404, detail="Dress not found")
        return dress
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching dress: {str(e)}")

@router.post("/", response_model=Dress)
async def create_dress(
    dress_data: DressCreate,
    dress_service: DressService = Depends(get_dress_service)
):
    """Create a new dress"""
    try:
        dress = await dress_service.create_dress(dress_data)
        return dress
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating dress: {str(e)}")

@router.put("/{dress_id}", response_model=Dress)
async def update_dress(
    dress_id: str,
    dress_update: DressUpdate,
    dress_service: DressService = Depends(get_dress_service)
):
    """Update a dress"""
    try:
        dress = await dress_service.update_dress(dress_id, dress_update)
        if not dress:
            raise HTTPException(status_code=404, detail="Dress not found")
        return dress
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error updating dress: {str(e)}")

@router.delete("/{dress_id}")
async def delete_dress(
    dress_id: str,
    dress_service: DressService = Depends(get_dress_service)
):
    """Delete a dress"""
    try:
        success = await dress_service.delete_dress(dress_id)
        if not success:
            raise HTTPException(status_code=404, detail="Dress not found")
        return {"message": "Dress deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting dress: {str(e)}")

@router.post("/seed")
async def seed_dresses(
    dress_service: DressService = Depends(get_dress_service)
):
    """Seed database with initial dress data"""
    try:
        await dress_service.seed_initial_data()
        return {"message": "Database seeded successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error seeding database: {str(e)}")