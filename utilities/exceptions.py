class ApiException(Exception):
    pass
class ProductNotFound(ApiException):
    pass
class InvalidResponse(ApiException):
    pass