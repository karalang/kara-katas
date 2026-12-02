"""LeetCode #2615: Sum of Distances -- the Python mirror of the ★ arm: the
indices grouped by value, and within a group the k-th index p answered
from the sums of the indices before it and after it."""


def distance(nums):
    groups = {}
    for i, x in enumerate(nums):
        groups.setdefault(x, []).append(i)
    answer = [0] * len(nums)
    for places in groups.values():
        after = sum(places)
        before = 0
        m = len(places)
        for k, p in enumerate(places):
            after -= p
            answer[p] = p * k - before + after - p * (m - k - 1)
            before += p
    return answer


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        [1, 3, 1, 1, 2],
        [0, 5, 3],
        [7],
        [2, 2],
        [4, 4, 4, 4],
        [1, 2, 1, 2, 1, 2],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {show(distance(nums))}")
    seed = [2615]
    for count, most, top in [(2000, 10, 4), (3, 1500, 20)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random(seed) % most + 1
            nums = [next_random(seed) % top + 1 for _ in range(n)]
            for x in distance(nums):
                total += x
                check = (check * 31 + x) % 1000000007
        print(f"{count} arrays of up to {most} numbers to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
