# Implement multi-dimensional array iterator (without additional list creation)
# flatten_iterate([1, 2, [3, [4], 5]]) -> 1, 2, 3, 4, 5

# def flatten_iterate(l):
#     s = str(l)
#     for i in s:
#         if i in '[,] ':
#             continue
#         else:
#             yield i

def flatten_iterate(l):
    for i in l:
        if type(i) == list:
            yield from flatten_iterate(i)
        else:
            yield i



for i in flatten_iterate([1, 2, [3, [4], 5]]):
    print(i)