# Create an iterator to zip multiple sequences: zip_sequences(*sequences)
# zip_sequences([1, 2], [3, 4], [5, 6]) -> first item should be [1, 3, 5]


class ZipSequences():
    def __init__(self, *sequences: tuple[list, ...]):
        self.sequences = sequences
        self.idx = 0
        self.min_length = min(len(seq) for seq in sequences) if sequences else 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.idx < self.min_length:
            result = [seq[self.idx] for seq in self.sequences]
            self.idx += 1
            return result
        else:
            raise StopIteration






zipseq = list(ZipSequences([1, 2], [3, 4], [5, 6]))
for i in zipseq:
    print(i)
