class ApiAssertions:
    @staticmethod
    def verify_status_code(response,expected_status):
        assert response.status==expected_status,\
            f"Expected {expected_status} but got {response.status}"
    @staticmethod
    def verify_key_exists(body,key):
        assert key in body,\
            f"{key} is missing"
    
    @staticmethod
    def verify_list_not_empty(value):
        assert len(value)>0,\
            "list is empty"                        
        