from services.base_service import BaseService
from utilities.config import BASE_URL

class ProductService(BaseService):
    def get_all_product(self):
        return self.get(f"{BASE_URL}/products")
    def get_product(self,product_id):
        return self.get(f"{BASE_URL}/products/{product_id}")
    def search_product(self,keyword):
        return self.get(f"{BASE_URL}/products/search?q={keyword}")
    def get_products_by_category(self,category):
        return self.get(f"{BASE_URL}/products/category/{category}")
    def get_products(self):
    
        return self.get(
        f"{BASE_URL}/products"
    )
    def get_category_products(self,category):
        return self.get(f"{BASE_URL}/products/category/{category}")   
    def get_products_paginated(self,limit,skip):
        return self.get(f"{BASE_URL}/products"f"?limit={limit}" f"&skip={skip}")
    def get_sorted_products(
        self):

        return self.get(
        f"{BASE_URL}/products"
        "?sortBy=price"
        "&order=asc"
    )             