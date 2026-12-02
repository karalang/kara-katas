# LeetCode #1865: Finding Pairs With a Certain Sum -- the bench in Python:
# the same ★ algorithm and workload as find_sum_pairs.kara.


class FindSumPairs:
    def __init__(self, nums1, nums2):
        self.nums1 = nums1
        self.nums2 = nums2
        self.counts = {}
        for x in nums2:
            self.counts[x] = self.counts.get(x, 0) + 1

    def add(self, index, val):
        old = self.nums2[index]
        self.counts[old] = self.counts.get(old, 0) - 1
        self.nums2[index] = old + val
        self.counts[old + val] = self.counts.get(old + val, 0) + 1

    def count(self, tot):
        pairs = 0
        for x in self.nums1:
            pairs += self.counts.get(tot - x, 0)
        return pairs


seed = 1865


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    nums1 = [1 + next_random() % 1000 for _ in range(1000)]
    nums2 = [1 + next_random() % 1000 for _ in range(100000)]
    pairs = FindSumPairs(nums1, nums2)
    check = 0
    for call in range(400000):
        r = check * 7 + call
        if r % 2 == 0:
            pairs.add(r % 100000, 1 + r % 1000)
            check = (check * 31 + 1) % 1000000007
        else:
            check = (check * 31 + pairs.count(2 + r % 2000)) % 1000000007
    print(f"400000 calls: checksum {check}")


main()
