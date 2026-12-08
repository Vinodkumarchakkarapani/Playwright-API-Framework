from utilities.config import BASE_URL
from utilities.logger import get_logger
from services.base_service import BaseService

logger=get_logger()

class UserService(BaseService):
    
    
    def get_user(self,user_id):
        logger.info(f"fetching user {user_id}")
        return self.get(f"{BASE_URL}/users/{user_id}")
    def get_users(self,page=1):
        return self.get(f"{BASE_URL}/users?page={page}")
    def create_user(self,payload):
        return self.post(f"{BASE_URL}/users",data=payload)
    