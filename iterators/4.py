# Implement function to generate combinations of length k from sequence:
# generate_combinations(sequence, k)
# func([1, 2, 3], 2) -> (1, 2), (1, 3), (2, 3)
def generate_combinations(sequence, k):
    result = []

    def next(start, comb):
        if len(comb) == k:
            result.append(tuple(comb))
        else:
            for i in range(start, len(sequence)):
                next(i + 1, comb + [sequence[i]])

    next(0, [])
    return result

for i in generate_combinations([1, 2, 3], 2):
    print(i)