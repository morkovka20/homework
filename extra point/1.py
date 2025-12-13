# Check if string is a palindrome
def palid(strg):
    fl = True
    for i in range(len(strg)): # loop is O(n)
        if strg[i] != strg[-1-i]: # O(1)
            fl = False

    return fl

print(palid('шалаш'))
print(palid('string'))
print(palid('woow'))

# O(n) * O(1) = O(n)
