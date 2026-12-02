# LeetCode #2936 bench -- mirror of blocks.kara: from each block's first
# cell, a binary search for its last cell.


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


def main():
    count, rounds = 60, 2
    cases = []
    for _ in range(count):
        lengths = []
        for _ in range(1000):
            a = next_random()
            b = next_random()
            lengths.append(1 + (a * 32768 + b) % 1000000000000)
        values = [1 + b * 40000 + next_random() for b in range(1000)]
        cases.append(BigArray(lengths, values))
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + count_blocks(nums) + rnd) % 1000000007
    print(f"{count} arrays of 1000 blocks, {rounds} rounds: checksum {check}")


main()
