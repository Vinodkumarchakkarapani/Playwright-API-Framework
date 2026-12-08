def test_ecommerce_flow(product_service,cart_service):
    product_response=(product_service.get_product(1))
    assert (product_response.status==200)
    payload ={
        "userId":1,
        "products":[
            {
                "id":1,
                "quantity":3
            }
        ]
    }
    cart_response=(cart_service.add_cart(payload))
    assert cart_response.status==201
    