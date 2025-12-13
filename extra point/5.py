# Every element in array repeats twice except for one, find it.
# Do not use additional data structures (clue – think of logical operators).

arr = [1, 2, 3, 5, 5, 7, 3, 1, 2]
a = 0
res = 0
for i in arr:
    res ^= i
print(res)

# O(n)