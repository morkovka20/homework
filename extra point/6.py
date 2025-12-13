# Find three numbers
# that are summing up to a target in a sorted list.

l = [1, 2, 3, 4, 59, 88, 100]

t = 160
for inside in range(len(l)):
    left = 0
    rigth = len(l) - 1
    sm = l[left] + l[rigth] + l[inside]
    while left < rigth:
        if sm == t:
            print(l[left], l[rigth], l[inside])
            break
        if sm < t:
            left += 1
        if sm > t:
            rigth -= 1
    else:
        print(-1)
# O(n^2) because two loops