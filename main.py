from fastapi import FastAPI
from mysite.api import category, product, product_image
from mysite.admin.setup import setup_admin
import uvicorn

market_app = FastAPI()

market_app.include_router(category.category_router)
market_app.include_router(product.product_router)
market_app.include_router(product_image.product_image_router)
setup_admin(market_app)


if __name__ == '__main__':
    uvicorn.run(market_app, host="127.0.0.1", port=8001)