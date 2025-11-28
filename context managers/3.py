# Create a cache manager that saves calculated values on exit
# and reuses them in different manager.

class CacheManager:
    def __init__(self):
        self.cache = {}

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        ...

    def get(self, key, func, *args, **kwargs):
        if key in self.cache:
            return self.cache[key]
        value = func(*args, **kwargs)
        self.cache[key] = str(value)
        return value


def square(n):
    return int(n**0.5)

with CacheManager() as cache:
    print(cache.get('square', square, 25))

with CacheManager() as cache:
    print(cache.get('square', square, 16))

