# LeetCode #2936: Number of Equal Numbers Blocks -- mirror of
# blocks.kara (★): from each block's first cell, a binary search for its
# last cell.


class BigArray:
    def __init__(self, lengths, values):
        self.ends = []
        total = 0
        for length in lengths:
            total += length
            self.ends.append(total)
        self.values = list(values)

    def at(self, index):
        lo, hi = 0, len(self.ends) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if self.ends[mid] > index:
                hi = mid
            else:
                lo = mid + 1
        return self.values[lo]

    def size(self):
        return self.ends[-1]


def count_blocks(nums):
    n = nums.size()
    blocks = 0
    start = 0
    while start < n:
        value = nums.at(start)
        lo, hi = start, n - 1
        while lo < hi:
            mid = lo + (hi - lo + 1) // 2
            if nums.at(mid) == value:
                lo = mid
            else:
                hi = mid - 1
        blocks += 1
        start = lo + 1
    return blocks


seed = 2936


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def from_cells(cells):
    lengths, values = [], []
    for x in cells:
        if values and values[-1] == x:
            lengths[-1] += 1
        else:
            lengths.append(1)
            values.append(x)
    return BigArray(lengths, values)


def main():
    examples = [[3, 3, 3, 3, 3], [1, 1, 1, 3, 9, 9, 9, 2, 10, 10], [1, 2, 3, 4, 5, 6, 7]]
    answers = [count_blocks(from_cells(c)) for c in examples]
    print(f"{answers[0]} {answers[1]} {answers[2]}")
    lengths = [1000000000000] * 1000
    lengths[999] += 1000000000000000 - 1000 * 1000000000000
    widest = BigArray(lengths, [1000000000 - b for b in range(1000)])
    print(f"{widest.size()} cells: {count_blocks(widest)} blocks")
    check = 0
    total = 0
    for _ in range(3000):
        k = 1 + next_random() % 80
        top = [1, 1000, 10000000000000][next_random() % 3]
        lengths = []
        for _ in range(k):
            a = next_random()
            b = next_random()
            lengths.append(1 + (a * 32768 + b) % top)
        values = [1 + b * 40000 + next_random() for b in range(k)]
        blocks = count_blocks(BigArray(lengths, values))
        total += blocks
        check = (check * 31 + blocks) % 1000000007
    print(f"3000 random arrays: {total} blocks, checksum {check}")


main()
