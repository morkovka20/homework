# Find two numbers in sorted array
# that are summing up to a given target or return -1.

l = [-1, 0, 3, 14, 59, 88, 101]

t = 100

left = 0
rigth = len(l) - 1
sm = l[left] + l[rigth]
while left < rigth:
    if sm == t:
        print(l[left], l[rigth])
        break
    if sm < t:
        left += 1
    if sm > t:
        rigth -= 1
else:
    print(-1)

# O(len(array)) => O(n)