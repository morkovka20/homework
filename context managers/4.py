# Create manager to mock object’s public attributes:
# with mock(obj, attr1=value1, attr2=value2, …)

import contextlib

@contextlib.contextmanager
def mock(obj, **kwargs):
    attributes = {}
    new_attr = []
    for attrb, value in kwargs.items():
        if attrb in obj.__dict__:
            attributes[attrb] = obj.__dict__[attrb]
            obj.__dict__[attrb] = value

        else:
            new_attr.append(attrb)

    try:
        yield obj

    finally:
        for attr, val in attributes.items():
            obj.__dict__[attr] = val

        for attr in new_attr:
            if attr in obj.__dict__:
                del obj.__dict__[attr]

class Class:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def __str__(self):
        return f'{self.__dict__.items()}'

cl = Class(1, 2, 3)
print(cl)


with mock(cl, a=4, b=5, c=6, new=100) as m:
    print(m)
    print(cl)

print(cl)




