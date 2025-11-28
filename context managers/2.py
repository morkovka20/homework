# Implement a manager that suppresses passed errors, but logs them
# import logging

class Manager():

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            print(exc_type)
