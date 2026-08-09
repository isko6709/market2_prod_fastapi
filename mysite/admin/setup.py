from .views import CategoryAdmin, ProductAdmin, ProductImageAdmin
from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine


def setup_admin(market_app: FastAPI):
    admin = Admin(market_app, engine)
    admin.add_view(CategoryAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(ProductImageAdmin)