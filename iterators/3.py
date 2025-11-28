# Create a prime number generator:
# generator should return all prime numbers less than given n.
# generate_primes(8) -> 1, 2, 3, 5, 7


def prime(n):
    if n == 1 or n == 2:
        return True
    if (n < 2) or (n % 2 == 0):
        return False

    for i in range(3, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# print(p(8))

class PrimIter:
    def __init__(self, n):
        self.n = n
        self.c = 1

    def __iter__(self):
        return self

    def __next__(self):
        while self.c < self.n:
            if prime(self.c):
                res = self.c
                self.c += 1
                return res
            self.c += 1
        raise StopIteration


iter = PrimIter(12)
for i in iter:
    print(i)
