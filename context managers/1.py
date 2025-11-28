# Create a transactional object saver:
# if there is not error – changed object is being returned,
# but on error original object should be preserved.


class Transactional():
    def __init__(self, obj):
        self.copy_obj = None
        self.orig_obj = obj

    def __enter__(self):
        self.copy_obj = self.orig_obj.copy()
        return self.orig_obj

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.orig_obj.clear()
            self.orig_obj.extend(self.copy_obj)
            print("Object recovered")
        return False


    print("hello")



lst = [1, 2, 3]
print(lst)

try:
    with Transactional(lst) as obj:
        obj.append(4)
        obj[0] = 5
        print(obj)
        raise ValueError()
except ValueError:
    print(f"catch error")

print(lst)

print(lst)
