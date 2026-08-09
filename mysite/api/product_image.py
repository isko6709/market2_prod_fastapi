from fastapi import APIRouter, HTTPException, Depends
from mysite.database.models import ProductImage
from mysite.database.schema import ProductImageInputSchema, ProductImageOutSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

product_image_router = APIRouter(prefix='/product-image', tags=['Product Images'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@product_image_router.post('/create/', response_model=ProductImageOutSchema)
async def create_product_image(product_image: ProductImageInputSchema, db: Session = Depends(get_db)):
    product_image_db = ProductImage(**product_image.dict())
    db.add(product_image_db)
    db.commit()
    db.refresh(product_image_db)
    return product_image_db


@product_image_router.get('/list/', response_model=List[ProductImageOutSchema])
async def list_product_images(db: Session = Depends(get_db)):
    return db.query(ProductImage).all()


@product_image_router.get('/detail/{product_image_id}/', response_model=ProductImageOutSchema)
async def get_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(detail="Product image not found", status_code=404)
    return product_image_db


@product_image_router.put('/update/{product_image_id}/', response_model=dict)
async def update_product_image(product_image_id: int, product_image: ProductImageInputSchema, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(detail="Product image not found", status_code=404)

    for key, value in product_image.dict().items():
        setattr(product_image_db, key, value)

    db.commit()
    db.refresh(product_image_db)
    return {'message': 'ProductImage был успешно изменен!'}


@product_image_router.delete('/delete/{product_image_id}/', response_model=dict)
async def delete_product_image(product_image_id: int, db: Session = Depends(get_db)):
    product_image_db = db.query(ProductImage).filter(ProductImage.id == product_image_id).first()
    if not product_image_db:
        raise HTTPException(detail="Product image not found", status_code=404)
    db.delete(product_image_db)
    db.commit()
    return {'message': 'ProductImage был успешно удален!'}
