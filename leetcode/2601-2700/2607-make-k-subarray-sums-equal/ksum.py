"""LeetCode #2607: Make K-Subarray Sums Equal -- the Python mirror of the
★ arm: the places that agree mod gcd(n, k) form a group, and each group
is moved to its median."""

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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        ([1, 4, 1, 3], 2),
        ([2, 5, 5, 7], 3),
        ([5], 1),
        ([1, 2, 3, 4, 5, 6], 4),
        ([1, 10], 1),
        ([1, 1000000000, 1], 3),
    ]
    for arr, k in fixed:
        print(f"{show(arr)}, k {k} -> {make_sub_k_sum_equal(arr, k)}")
    seed = [2607]
    for count, longest, top in [(2000, 10, 20), (3, 2000, 1000000000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = longest if count == 3 else next_random(seed) % longest + 1
            arr = [(next_random(seed) * 32768 + next_random(seed)) % top + 1 for _ in range(n)]
            k = next_random(seed) % n + 1
            answer = make_sub_k_sum_equal(arr, k)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} arrays of up to {longest} numbers to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
