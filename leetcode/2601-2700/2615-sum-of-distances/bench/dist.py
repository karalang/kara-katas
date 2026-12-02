"""LeetCode #2615: Sum of Distances -- the ★ arm in Python, benched: the
indices grouped by value in a dict, each group answered from the sums
before and after each place, and the same workload as dist.kara."""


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


def main():
    seed = 2615

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    n = 50000
    nums = [next_random() % 1000 + 1 for _ in range(n)]
    check = 0
    for pass_ in range(200):
        for _ in range(50):
            hi = next_random()
            at = (hi * 32768 + next_random()) % n
            nums[at] = next_random() % 1000 + 1
        total = sum(distance(nums))
        check = (check * 31 + total % 1000000007 + pass_) % 1000000007
    print(f"200 passes over 50000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
