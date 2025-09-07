from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

class Dress(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    image: str
    theme_color: str
    accent_color: str
    price_per_day: float = 150.0
    size_available: List[str] = ["XS", "S", "M", "L", "XL"]
    category: str = "evening"
    is_featured: bool = True
    is_available: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)

class DressCreate(BaseModel):
    name: str
    description: str
    image: str
    theme_color: str
    accent_color: str
    price_per_day: float = 150.0
    size_available: List[str] = ["XS", "S", "M", "L", "XL"]
    category: str = "evening"
    is_featured: bool = True
    is_available: bool = True

class DressUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    image: Optional[str] = None
    theme_color: Optional[str] = None
    accent_color: Optional[str] = None
    price_per_day: Optional[float] = None
    size_available: Optional[List[str]] = None
    category: Optional[str] = None
    is_featured: Optional[bool] = None
    is_available: Optional[bool] = None