# LeetCode #1991: Find the Middle Index in Array -- the ★ arm in Python


def find_middle_index(nums):
    # the sum to the left of each place kept as the walk goes, and the sum
    # to its right the total less that and the place's own value; the
    # first place where the two agree
    total = sum(nums)
    left = 0
    for i, v in enumerate(nums):
        if left == total - left - v:
            return i
        left += v
    return -1


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_values(n, limit):
    return [next_random() % (2 * limit + 1) - limit for _ in range(n)]


def main():
    global seed
    f = find_middle_index
    print(f"{f([2, 3, -1, 8, 4])} {f([1, -1, 4])} {f([2, 5])}")
    edges = [f([0]), f([5]), f([0, 0, 0]), f([1, 0]), f([-1, -1, -1, 0, 1, 1]), f([1, 2, 3])]
    print(" ".join(str(e) for e in edges))
    seed = 1991
    ones = [1000] * 100
    ones[50] = -1000
    cancel = [1000 if i % 2 == 0 else -1000 for i in range(99)]
    cancel[98] = 0
    cancel.append(-1000)
    most = [f([0] * 100), f(ones), f(cancel), f(random_values(100, 1000))]
    print(f"the most: {' '.join(str(e) for e in most)}")
    none = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        got = f(random_values(n, 3))
        if got == -1:
            none += 1
        check = (check * 31 + got + 2) % 1000000007
    print(f"3000 random cases: {none} with no middle, checksum {check}")


main()
