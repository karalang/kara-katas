# LeetCode #1877: Minimize Maximum Pair Sum in Array -- the bench in Python:
# the same ★ algorithm and workload as min_pair_sum.kara.


def min_pair_sum(nums):
    s = sorted(nums)
    n = len(s)
    most = 0
    for i in range(n // 2):
        most = max(most, s[i] + s[n - 1 - i])
    return most


seed = 1877


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = [[1 + next_random() % 100000 for _ in range(10000)] for _ in range(200)]
    check = 0
    for call in range(1000):
        most = min_pair_sum(lists[(check * 7 + call) % 200])
        check = (check * 31 + most) % 1000000007
    print(f"1000 calls: checksum {check}")


main()
