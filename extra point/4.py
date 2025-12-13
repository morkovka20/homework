# Move all zeros in a list into its end
# maintaining order of all other elements.
# Do not use extra list.

lst = [0, 1, 2, 0, 56, 7, 0, 11, 1, 3]
c = lst.count(0)
for i in range(c): #loop is O(n)
    lst.remove(0) # this method also - O(n)
    lst.append(0)

print(lst)

# so O(n^2)