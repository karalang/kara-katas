# LeetCode #1889: Minimum Space Wasted From Packaging -- the bench in Python:
# the same ★ algorithm and workload as min_wasted_space.kara.
from bisect import bisect_right


def min_wasted_space(packages, boxes):
    p = sorted(packages)
    total = sum(p)
    largest = p[-1]
    best = -1
    for supplier in boxes:
        b = sorted(supplier)
        if b[-1] < largest:
            continue
        space = 0
        packed = 0
        for size in b:
            upto = bisect_right(p, size)
            space += size * (upto - packed)
            packed = upto
        if best < 0 or space < best:
            best = space
    return -1 if best < 0 else (best - total) % 1000000007


seed = 1889


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for _ in range(10):
        p = [1 + next_random() % 100000 for _ in range(100000)]
        b = [[1 + next_random() % 100000 for _ in range(100)] for _ in range(1000)]
        cases.append((p, b))
    check = 0
    for call in range(100):
        p, b = cases[(check * 7 + call) % 10]
        check = (check * 31 + min_wasted_space(p, b) + 1) % 1000000007
    print(f"100 calls: checksum {check}")


main()
