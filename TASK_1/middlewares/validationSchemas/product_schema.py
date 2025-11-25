from pydantic import BaseModel, Field, validator
from uuid import UUID
from datetime import datetime
from typing import Optional

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)

    @validator("name")
    def name_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Product name is required")
        if len(v.strip()) < 2:
            raise ValueError("Product name should be at least 2 characters")
        return v.strip()

    @validator("description")
    def description_trim(cls, v):
        if v:
            return v.strip()
        return v

    @validator("price")
    def price_positive(cls, v):
        if v <= 0:
            raise ValueError("Price must be greater than 0")
        return v

    @validator("stock")
    def stock_non_negative(cls, v):
        if v < 0:
            raise ValueError("Stock cannot be negative")
        return v

class ProductData(BaseModel):
    id: UUID
    name: str
    description: Optional[str]
    price: float
    stock: int
    created: datetime
    updated: datetime


class DeleteProduct(BaseModel):
    status:int
    message:str




