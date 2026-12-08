class BaseService:

    def __init__(self, api_context):
        self.api = api_context

    def get(self, url, **kwargs):
        print(f"GET: {url}")
        response=self.api.get(url,**kwargs)
        print(f"STATUS: {response.status}")
        return response

    def post(self, url, **kwargs):
        print(f"POST: {url}")
        response=self.api.post(url,**kwargs)
        print(f"STATUS: {response.status}")
        return response

    def put(self, url, **kwargs):
        print(f"PUT: {url}")
        response=self.api.put(url,**kwargs)
        print(f"STATUS:{response.status}")
        return response

    def patch(self, url, **kwargs):
        print(f"PATCH: {url}")
        response=self.api.patch(url,**kwargs)
        print(f"STATUS: {response.status}")
        return response

    def delete(self, url, **kwargs):
        print(f"Delete:{url}")
        response=self.api.delete(url,**kwargs)
        print(f"STATUS: {response.status}")
        return response