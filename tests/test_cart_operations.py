from test_data.cart_payload import CartPayload
from models.cart_model import (
    CartModel
)
import pytest

def test_add_cart(cart_service):
    payload=(CartPayload.add_cart())
    response=(cart_service.add_cart(payload))
    assert response.status==201
    body=response.json()
    assert body['products']

def test_update_cart(cart_service):
    payload=(CartPayload.update_cart())
    response=(cart_service.update_cart(1,payload))
    assert response.status==200
    body=response.json()
    assert body["products"]

def test_delete_cart(cart_service):
    response=(cart_service.delete_cart(1))
    assert response.status ==200
    body=response.json()
    assert body['isDeleted'] is True     
    
def test_cart_schema(
        cart_service):

    response = (
        cart_service.get_cart(1)
    )

    CartModel(
        **response.json()
    )    

def test_cart_business_flow(
        product_service,
        cart_service):

    product = (
        product_service.get_product(1)
    )

    assert product.status == 200

    payload = {
        "userId": 1,
        "products": [
            {
                "id": 1,
                "quantity": 2
            }
        ]
    }

    cart = (
        cart_service.add_cart(
            payload
        )
    )

    assert cart.status == 201      
@pytest.mark.smoke    
def test_category_products(product_service):
    response=(product_service.get_category_products("smartphones"))
    assert response.status ==200
    body=response.json()
    assert len(body['products'])>0
        
@pytest.mark.parametrize("product_id",[1,2,3,4,5])
def test_multiple_products(product_service,product_id):
    response=(product_service.get_product(product_id)) 
    assert response.status==200       