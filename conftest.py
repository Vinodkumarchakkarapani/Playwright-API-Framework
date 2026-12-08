import pytest
from playwright.sync_api import sync_playwright
from services.user_service import UserService
from services.auth_service import AuthService
from services.product_service import ProductService
from services.cart_service import CartService

@pytest.fixture(scope="session")
def api_context():
    with sync_playwright() as p:
        request_context = p.request.new_context()
        yield request_context
        request_context.dispose()
        
@pytest.fixture
def user_service(api_context):
    
    return UserService(api_context)

@pytest.fixture
def auth_service(api_context):
    return AuthService(api_context)

@pytest.fixture
def product_service(api_context):
    return ProductService(api_context)

@pytest.fixture
def cart_service(api_context):   
    return CartService(api_context) 
