"""LeetCode #2607: Make K-Subarray Sums Equal -- the ★ arm in Python,
benched: the same gcd groups and medians, and the same workload as
ksum.kara."""

from math import gcd


def make_sub_k_sum_equal(arr, k):
    n = len(arr)
    g = gcd(n, k)
    total = 0
    for start in range(g):
        group = sorted(arr[start::g])
        median = group[len(group) // 2]
        total += sum(abs(x - median) for x in group)
    return total


def main():
    seed = 2607

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = next_random()
        return hi * 32768 + next_random()

    arr = [wide() % 1000000000 + 1 for _ in range(100000)]
    check = 0
    for p in range(200):
        for _ in range(10):
            i = next_random() % 100000
            arr[i] = wide() % 1000000000 + 1
        k = wide() % 100000 + 1
        check = (check * 31 + make_sub_k_sum_equal(arr, k) % 1000000007 + p) % 1000000007
    print(f"200 passes over 100000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
