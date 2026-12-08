from services.base_service import BaseService
from utilities.config import BASE_URL

class CartService(BaseService):
    def get_cart(self,cart_id):
        return self.get(f"{BASE_URL}/carts/{cart_id}")
    def get_all_carts(self):
        return self.get(f"{BASE_URL}/carts")
    def get_user_carts(self,user_id):
        return self.get(f"{BASE_URL}/carts/{user_id}")
    def add_cart(self,payload):
        return self.post(f"{BASE_URL}/carts/add",data=payload)
    def update_cart(self,cart_id,payload):
        return self.put(f"{BASE_URL}/carts/{cart_id}",data=payload)
    def delete_cart(self,cart_id):
        return self.delete(f"{BASE_URL}/carts/{cart_id}")    