class ResponseValidator:
    @staticmethod
    def validate_user_response(body):
        assert 'data' in body
        assert 'id' in body['data']
        assert 'email' in body['data']
        assert 'first_name' in body['data']
        assert 'last_name' in body['data']
        