from models.product_model import(ProductModel)
import pytest
import pytest_check as check
from test_data.product_ids import (
    PRODUCT_IDS
)
def test_get_single_product(product_service):
    response=product_service.get_product(1)
    assert response.status==200
    body=response.json()
    assert body['id']==1
    assert body['title']
    assert body['price']>0
    
def test_search_product(product_service):
    response=product_service.search_product('phone')
    assert response.status==200
    body=response.json()
    assert len(body["products"])>0   
    
def test_get_cart(cart_service):
    response=cart_service.get_cart(1)
    assert response.status==200
    body=response.json()     
    assert body['id']==1
    assert len(body['products'])>0

def test_get_product(product_service):
    response=product_service.get_product(1)
    assert response.status ==200
    body=response.json()
    assert body['id']==1
    assert body['title']
    assert body['price']>0

def test_get_products(product_service):
    response=product_service.get_products()
    assert response.status ==200
    body=response.json()
    assert body['total']>0    

def test_get_cart(cart_service):
    response=cart_service.get_cart(1)
    assert response.status==200
    body=response.json()
    assert body['id']==1
    assert len(body["products"])>0
    
def test_user_cart(cart_service):
    response=cart_service.get_user_carts(5)
    assert response.status==200
    body=response.json()
    assert body["userId"]==5
    assert len(body["products"])>0
def test_product_schema(product_service):
    
    response = product_service.get_product(1)

    body = response.json()

    product = ProductModel(**body)

    assert product.id == 1
        

@pytest.mark.parametrize(
    "product_id",
    PRODUCT_IDS
)
def test_products(
        product_service,
        product_id):

    response = (
        product_service
        .get_product(
            product_id
        )
    )

    assert response.status == 200 
    



def test_product_details(
        product_service):

    response = (
        product_service
        .get_product(1)
    )

    body = response.json()

    check.equal(
        body["id"],
        1
    )

    check.is_true(
        body["price"] > 0
    )

    check.is_true(
        body["title"]
    )                       