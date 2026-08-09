from .db import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, ForeignKey, Text, DateTime
from datetime import datetime


class Category(Base):
    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    category_image: Mapped[str] = mapped_column(String)
    category_name: Mapped[str] = mapped_column(String)


class Product(Base):
    __tablename__ = 'product'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))
    product_name: Mapped[str] = mapped_column(String)
    price: Mapped[int] = mapped_column(Integer)
    article_number: Mapped[str] = mapped_column(String, unique=True)
    is_official: Mapped[bool] = mapped_column(Boolean)
    video: Mapped[str] = mapped_column(String, nullable=True)
    description: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    owner: Mapped[int] = mapped_column(Integer)


class ProductImage(Base):
    __tablename__ = 'product_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product_image: Mapped[str] = mapped_column(String)