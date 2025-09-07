from motor.motor_asyncio import AsyncIOMotorDatabase
from models.dress import Dress, DressCreate, DressUpdate
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class DressService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.collection = db.dresses

    async def create_dress(self, dress_data: DressCreate) -> Dress:
        """Create a new dress"""
        try:
            dress = Dress(**dress_data.dict())
            await self.collection.insert_one(dress.dict())
            logger.info(f"Created dress: {dress.name}")
            return dress
        except Exception as e:
            logger.error(f"Error creating dress: {str(e)}")
            raise

    async def get_all_dresses(self, is_featured: Optional[bool] = None) -> List[Dress]:
        """Get all dresses, optionally filter by featured status"""
        try:
            query = {}
            if is_featured is not None:
                query["is_featured"] = is_featured
            
            cursor = self.collection.find(query).sort("created_at", -1)
            dresses = await cursor.to_list(1000)
            return [Dress(**dress) for dress in dresses]
        except Exception as e:
            logger.error(f"Error fetching dresses: {str(e)}")
            raise

    async def get_dress_by_id(self, dress_id: str) -> Optional[Dress]:
        """Get a specific dress by ID"""
        try:
            dress_data = await self.collection.find_one({"id": dress_id})
            if dress_data:
                return Dress(**dress_data)
            return None
        except Exception as e:
            logger.error(f"Error fetching dress {dress_id}: {str(e)}")
            raise

    async def update_dress(self, dress_id: str, dress_update: DressUpdate) -> Optional[Dress]:
        """Update a dress"""
        try:
            update_data = {k: v for k, v in dress_update.dict().items() if v is not None}
            if not update_data:
                return await self.get_dress_by_id(dress_id)
            
            result = await self.collection.update_one(
                {"id": dress_id},
                {"$set": update_data}
            )
            
            if result.modified_count:
                return await self.get_dress_by_id(dress_id)
            return None
        except Exception as e:
            logger.error(f"Error updating dress {dress_id}: {str(e)}")
            raise

    async def delete_dress(self, dress_id: str) -> bool:
        """Delete a dress"""
        try:
            result = await self.collection.delete_one({"id": dress_id})
            return result.deleted_count > 0
        except Exception as e:
            logger.error(f"Error deleting dress {dress_id}: {str(e)}")
            raise

    async def seed_initial_data(self):
        """Seed database with initial dress data"""
        try:
            # Check if data already exists
            existing_count = await self.collection.count_documents({})
            if existing_count > 0:
                logger.info("Dress data already exists, skipping seed")
                return

            # Initial dress data from mock
            initial_dresses = [
                DressCreate(
                    name="Celestial Elegance",
                    description="A breathtaking evening gown with intricate beadwork and flowing silhouette.",
                    image="https://images.unsplash.com/photo-1675294293068-18144bbfd0bf?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzd8MHwxfHNlYXJjaHwxfHxsdXh1cnklMjBldmVuaW5nJTIwZHJlc3Nlc3xlbnwwfHx8fDE3NTcyODM1OTB8MA&ixlib=rb-4.1.0&q=85",
                    theme_color="#1a1a2e",
                    accent_color="#16213e",
                    price_per_day=225.0
                ),
                DressCreate(
                    name="Royal Sophistication",
                    description="Timeless sophistication meets modern luxury in this stunning piece.",
                    image="https://images.unsplash.com/photo-1675294291503-5d47eaba7485?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzd8MHwxfHNlYXJjaHwyfHxsdXh1cnklMjBldmVuaW5nJTIwZHJlc3Nlc3xlbnwwfHx8fDE3NTcyODM1OTB8MA&ixlib=rb-4.1.0&q=85",
                    theme_color="#2c1810",
                    accent_color="#3d2417",
                    price_per_day=195.0
                ),
                DressCreate(
                    name="Ethereal Dreams",
                    description="Delicate craftsmanship showcased in this heavenly creation.",
                    image="https://images.unsplash.com/photo-1675294297325-0b78ef21dbc1?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzd8MHwxfHNlYXJjaHwzfHxsdXh1cnklMjBldmVuaW5nJTIwZHJlc3Nlc3xlbnwwfHx8fDE3NTcyODM1OTB8MA&ixlib=rb-4.1.0&q=85",
                    theme_color="#1f1f1f",
                    accent_color="#2a2a2a",
                    price_per_day=175.0
                ),
                DressCreate(
                    name="Blush Magnificence",
                    description="Romantic elegance captured in luxurious fabric and perfect tailoring.",
                    image="https://images.unsplash.com/photo-1675294294829-9d071dd6bd62?crop=entropy&cs=srgb&fm=jpg&ixid=M3w3NDk1Nzd8MHwxfHNlYXJjaHw0fHxsdXh1cnklMjBldmVuaW5nJTIwZHJlc3Nlc3xlbnwwfHx8fDE3NTcyODM1OTB8MA&ixlib=rb-4.1.0&q=85",
                    theme_color="#2d1b1b",
                    accent_color="#3f2626",
                    price_per_day=210.0
                ),
                DressCreate(
                    name="Golden Opulence",
                    description="A masterpiece of design that embodies luxury and grace.",
                    image="https://images.pexels.com/photos/3419716/pexels-photo-3419716.jpeg",
                    theme_color="#1c1c1c",
                    accent_color="#282828",
                    price_per_day=250.0
                )
            ]

            # Insert all dresses
            for dress_data in initial_dresses:
                await self.create_dress(dress_data)
            
            logger.info(f"Successfully seeded {len(initial_dresses)} dresses")
            
        except Exception as e:
            logger.error(f"Error seeding dress data: {str(e)}")
            raise