class CartPayload:
    @staticmethod
    def add_cart():
        return {
            "userId":1,
            "products":[
                {
                "id":1,
                "quantity":2
            }
            ]
        }
    @staticmethod
    def update_cart():
        return {
            "merge":True,
            "products":[
                {
                    "id":1,
                    "quantity":5
                }
            ]
        }        