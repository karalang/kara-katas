# LeetCode #1877: Minimize Maximum Pair Sum in Array -- the ★ arm in Python


def min_pair_sum(nums):
    s = sorted(nums)
    n = len(s)
    most = 0
    for i in range(n // 2):
        most = max(most, s[i] + s[n - 1 - i])
    return most


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{min_pair_sum([3, 5, 2, 3])} {min_pair_sum([3, 5, 4, 2, 4, 6])}")
    print(" ".join(str(min_pair_sum(x)) for x in [[1, 100000], [7, 7, 7, 7], [1, 1, 1, 100000], [1, 9, 9, 1]]))
    ascending = list(range(1, 100001))
    tops = [100000] * 100000
    seed = 1877
    random = [1 + next_random() % 100000 for _ in range(100000)]
    print(f"the most: {min_pair_sum(ascending)} {min_pair_sum(tops)} {min_pair_sum(random)}")
    check = 0
    total = 0
    for _ in range(3000):
        n = 2 * (1 + next_random() % 8)
        nums = [1 + next_random() % 30 for _ in range(n)]
        most = min_pair_sum(nums)
        total += most
        check = (check * 31 + most) % 1000000007
    print(f"3000 random cases: sums to {total}, checksum {check}")


if __name__ == "__main__":
    main()
