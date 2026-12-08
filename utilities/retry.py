import time

def retry(retries=3,delay=2):
    def decorator(func):
        def wrapper(*args,**kwargs):
            for attempt in range(retries):
                try:
                    return func(*args,**kwargs)
                except Exception:
                    time.sleep(delay)
            raise Exception("Max retries exceeded")
        return wrapper
    return decorator
    