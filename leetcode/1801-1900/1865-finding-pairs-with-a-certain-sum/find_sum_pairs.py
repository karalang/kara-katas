# LeetCode #1865: Finding Pairs With a Certain Sum -- the ★ arm in Python


class FindSumPairs:
    def __init__(self, nums1, nums2):
        self.nums1 = nums1
        self.nums2 = nums2
        # how many of `nums2` hold each value
        self.counts = {}
        for x in nums2:
            self.counts[x] = self.counts.get(x, 0) + 1

    def add(self, index, val):
        old = self.nums2[index]
        self.counts[old] = self.counts.get(old, 0) - 1
        self.nums2[index] = old + val
        self.counts[old + val] = self.counts.get(old + val, 0) + 1

    # each number of the short list looks up its partner among the counts
    def count(self, tot):
        return sum(self.counts.get(tot - x, 0) for x in self.nums1)


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


# the calls after the constructor: `[0, index, val]` is `add`, `[1, tot]`
# is `count`; the counts come back in order
def run(nums1, nums2, ops):
    pairs = FindSumPairs(list(nums1), list(nums2))
    out = []
    for op in ops:
        if op[0] == 0:
            pairs.add(op[1], op[2])
        else:
            out.append(pairs.count(op[1]))
    return out


# `calls` calls drawn at random, about half of them `add`s
def drawn_ops(n2, calls, most_val, most_tot):
    ops = []
    for _ in range(calls):
        if next_random() % 2 == 0:
            index = next_random() % n2
            ops.append([0, index, 1 + next_random() % most_val])
        else:
            ops.append([1, 2 + next_random() % most_tot])
    return ops


def fold(check, counts):
    for x in counts:
        check = (check * 31 + x) % 1000000007
    return check


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    global seed
    example = [[1, 7], [0, 3, 2], [1, 8], [1, 4], [0, 0, 1], [0, 1, 1], [1, 7]]
    print(show(run([1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4], example)))
    one = run([1], [1], [[1, 2], [1, 3], [0, 0, 1], [1, 3]])
    largest = run([1000000000], [100000], [[1, 1000100000], [0, 0, 100000], [1, 1000200000]])
    moved = run([5, 5], [5, 5], [[1, 10], [0, 0, 100000], [1, 10], [1, 100010]])
    print(f"{show(one)} {show(largest)} {show(moved)}")
    seed = 1865
    nums1 = [1 + next_random() % 1000 for _ in range(1000)]
    nums2 = [1 + next_random() % 1000 for _ in range(100000)]
    ops = drawn_ops(100000, 2000, 1000, 2000)
    counts = run(nums1, nums2, ops)
    print(f"the most: {len(counts)} counts, {sum(counts)} pairs, checksum {fold(0, counts)}")
    check = 0
    counted = 0
    for _ in range(300):
        n1 = 1 + next_random() % 8
        n2 = 1 + next_random() % 8
        a = [1 + next_random() % 10 for _ in range(n1)]
        b = [1 + next_random() % 10 for _ in range(n2)]
        calls = 1 + next_random() % 20
        ops = drawn_ops(n2, calls, 5, 25)
        counts = run(a, b, ops)
        counted += len(counts)
        check = fold(check, counts)
    print(f"300 random cases: {counted} counts, checksum {check}")


main()
