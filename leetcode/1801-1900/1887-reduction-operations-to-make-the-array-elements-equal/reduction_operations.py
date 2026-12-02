# LeetCode #1887: Reduction Operations to Make the Array Elements Equal --
# the ★ arm in Python


def reduction_operations(nums):
    s = sorted(nums)
    below = 0
    ops = 0
    for i in range(1, len(s)):
        if s[i] != s[i - 1]:
            below += 1
        ops += below
    return ops


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{reduction_operations([5, 1, 3])} {reduction_operations([1, 1, 1])} {reduction_operations([1, 1, 2, 2, 3])}")
    edges = [
        reduction_operations([7]),
        reduction_operations([4, 4]),
        reduction_operations([1, 2]),
        reduction_operations([1, 2, 3, 4]),
        reduction_operations([4, 3, 2, 1]),
        reduction_operations([2, 2, 1, 1]),
        reduction_operations([1, 3, 3, 3]),
    ]
    print(" ".join(str(k) for k in edges))
    seed = 1887
    distinct = [50000 - i for i in range(50000)]
    rnd = [1 + next_random() % 50000 for _ in range(50000)]
    two = [1 if i % 2 == 0 else 50000 for i in range(50000)]
    print(f"the most: {reduction_operations(distinct)} {reduction_operations(rnd)} {reduction_operations(two)}")
    none = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        nums = [1 + next_random() % 6 for _ in range(n)]
        k = reduction_operations(nums)
        if k == 0:
            none += 1
        check = (check * 31 + k) % 1000000007
    print(f"3000 random cases: {none} already equal, checksum {check}")


if __name__ == "__main__":
    main()
