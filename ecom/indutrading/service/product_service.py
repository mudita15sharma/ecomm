from indutrading.models import Product, Category
from datetime import date

class ProductService:

    @staticmethod
    def create_product(name, price, purchase_date, stock, category_id):
        category = Category.objects.get(id=category_id)
        return Product.objects.create(
            name=name,
            price=price,
            purchase_date=purchase_date,
            stock=stock,
            category=category
        )

    @staticmethod
    def get_all_products():
        return Product.objects.select_related('category')

    @staticmethod
    def get_products_by_category(category_id):
        return Product.objects.filter(category_id=category_id)
