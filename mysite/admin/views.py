from mysite.database.models import Category, Product, ProductImage
from sqladmin import ModelView

class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.category_name]


class ProductAdmin(ModelView, model=Product):
    column_list = [Product.id, Product.product_name, Product.category_id, Product.price]


class ProductImageAdmin(ModelView, model=ProductImage):
    column_list = [ProductImage.id, ProductImage.product_id, ProductImage.product_image]