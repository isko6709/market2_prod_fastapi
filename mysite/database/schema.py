from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class CategoryInputSchema(BaseModel):
    category_image: str
    category_name: str


class CategoryOutSchema(BaseModel):
    id: int
    category_image: str
    category_name: str


class ProductInputSchema(BaseModel):
    category_id: int
    product_name: str
    price: int
    article_number: str
    is_official: bool
    video: Optional[str]
    description: str
    owner: int


class ProductOutSchema(BaseModel):
    id: int
    category_id: int
    product_name: str
    price: int
    article_number: str
    is_official: bool
    video: Optional[str]
    description: str
    created_date: datetime
    owner: int


class ProductImageInputSchema(BaseModel):
    product_id: int
    product_image: str


class ProductImageOutSchema(BaseModel):
    id: int
    product_id: int
    product_image: str