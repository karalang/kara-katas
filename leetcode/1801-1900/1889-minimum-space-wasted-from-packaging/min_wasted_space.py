# LeetCode #1889: Minimum Space Wasted From Packaging --
# the ★ arm in Python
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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    e1 = min_wasted_space([2, 3, 5], [[4, 8], [2, 8]])
    e2 = min_wasted_space([2, 3, 5], [[1, 4], [2, 3], [3, 4]])
    e3 = min_wasted_space([3, 5, 8, 10, 11, 12], [[12], [11, 9], [10, 5, 14]])
    print(f"{e1} {e2} {e3}")
    edges = [
        min_wasted_space([5], [[5]]),
        min_wasted_space([5], [[4]]),
        min_wasted_space([1], [[100000]]),
        min_wasted_space([3, 7], [[6, 3], [8]]),
        min_wasted_space([4, 4, 4], [[5]]),
        min_wasted_space([1, 2, 3], [[9, 3, 2, 1]]),
        min_wasted_space([6], [[1, 2, 7]]),
    ]
    print(" ".join(str(k) for k in edges))
    seed = 1889
    p = [1 + next_random() % 100000 for _ in range(100000)]
    one = [1 + next_random() % 100000 for _ in range(99999)]
    one.append(100000)
    a = min_wasted_space(p, [one])
    b = min_wasted_space([1] * 100000, [[100000] for _ in range(100000)])
    many = [[1 + next_random() % 100000 for _ in range(100)] for _ in range(1000)]
    c = min_wasted_space(p, many)
    print(f"the most: {a} {b} {c}")
    none = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        packages = [1 + next_random() % 10 for _ in range(n)]
        m = 1 + next_random() % 4
        boxes = []
        for _ in range(m):
            k = 1 + next_random() % 4
            boxes.append([1 + next_random() % 10 for _ in range(k)])
        w = min_wasted_space(packages, boxes)
        if w < 0:
            none += 1
        check = (check * 31 + w + 1) % 1000000007
    print(f"3000 random cases: {none} with no supplier, checksum {check}")


if __name__ == "__main__":
    main()
