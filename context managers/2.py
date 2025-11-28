# Implement a manager that suppresses passed errors, but logs them
# import logging

class Manager():
    def __init__(self, obj):
        self.obj = obj

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            print(f"{exc_type} - {exc_val}")
        return True


with Manager('hi') as obj:
    "nsks" + 5