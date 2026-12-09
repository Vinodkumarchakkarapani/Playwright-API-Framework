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
    
    
def test_validate_headers(product_service):
    response=(product_service.get_product(1))
    assert response.status==200
    headers=response.headers
    assert ("application/json" in headers['content-type'])
def test_response_time(product_service):
    response=(product_service.get_product(1))
    assert response.status==200
    print(response)    
def test_pagination(product_service):
    response=(product_service.get_products_paginated(limit=5,skip=0))
    body=response.json()        
    assert body['limit']==5
    assert len(body['products'])==5

def test_second_page(
        product_service):

    response = (
        product_service
        .get_products_paginated(
            limit=5,
            skip=5
        )
    )

    body = response.json()

    assert body["skip"] == 5  
    
      
def test_filtered_products(
        product_service):

    response = (
        product_service
        .search_product(
            "phone"
        )
    )

    body = response.json()
    assert len(body["products"])>0

    for product in body["products"]:

        searchable_text=(product["title"]+product.get("description","")+product.get("category","")).lower() 
        assert "phone" in searchable_text   
def test_category_validation(
        product_service):

    response = (
        product_service
        .get_category_products(
            "smartphones"
        )
    )

    body = response.json()

    for product in body["products"]:

        assert (
            product["category"]
            ==
            "smartphones"
        )    
        
def test_price_sorting(
        product_service):

    response = (
        product_service
        .get_sorted_products()
    )

    products = (
        response.json()
        ["products"]
    )

    prices = [
        p["price"]
        for p in products
    ]

    assert (
        prices
        ==
        sorted(prices)
    )

def test_product_data_integrity(
        product_service):

    response = (
        product_service
        .get_product(1)
    )

    body = response.json()

    assert body["id"] > 0

    assert body["price"] > 0

    assert body["title"]   


@pytest.mark.parametrize(
    "keyword",
    [
        "phone",
        "laptop",
        "watch"
    ]
)
def test_search_keywords(
        product_service,
        keyword):

    response = (
        product_service
        .search_product(
            keyword
        )
    )

    assert response.status == 200
    
def test_search_products(
        product_service):

    response = (
        product_service
        .search_product("phone")
    )

    assert response.status == 200

    body = response.json()

    assert body["total"] > 0

    assert len(body["products"]) > 0    
    

import pytest_check as check


def test_product_details(
        product_service):

    body = (
        product_service
        .get_product(1)
        .json()
    )

    check.equal(
        body["id"],
        1
    )

    check.is_true(
        body["price"] > 0
    )

    check.is_true(
        len(body["title"]) > 0
    )