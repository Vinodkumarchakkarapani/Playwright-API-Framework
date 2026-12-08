from services.base_service import BaseService
from utilities.config import (BASE_URL,USERNAME,PASSWORD)
import json

class AuthService(BaseService):
    def login(self):
        payload={
            'username':USERNAME,
            'password':PASSWORD
        }
        print("Payload:",payload)
        return self.post(
    f"{BASE_URL}/auth/login",
    
    data=payload
)