# LeetCode #3229 -- work on the differences d = target - nums. One
# operation moves a stretch of d by 1 toward 0, so where d keeps its
# sign a place can ride the operations of its left neighbour and pays
# only what it rises above it; where the sign turns, or at the start,
# it pays its whole size. One pass. O(n)


def minimum_operations(nums, target):
    total = 0
    previous = 0
    for i in range(len(nums)):
        d = target[i] - nums[i]
        if (d > 0 and previous > 0) or (d < 0 and previous < 0):
            total += max(abs(d) - abs(previous), 0)
        else:
            total += abs(d)
        previous = d
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(low, high, seed):
    a = next_random(seed)
    return low + (a * 32768 + next_random(seed)) % (high - low + 1)


def main():
    cases = [
        ([3, 5, 1, 2], [4, 6, 2, 4]),
        ([1, 3, 2], [2, 1, 4]),
        ([7, 7, 7], [7, 7, 7]),
        ([1], [100000000]),
        ([5, 5, 5, 5], [6, 4, 6, 4]),
        ([1, 1, 1, 1, 1], [9, 4, 1, 4, 9]),
    ]
    answers = [minimum_operations(nums, target) for nums, target in cases]
    print("[" + ", ".join(map(str, answers)) + "]")
    seed = [3229]
    nums = [draw(1, 100000000, seed) for _ in range(100000)]
    target = [draw(1, 100000000, seed) for _ in range(100000)]
    ramp = [1 + i * 1000 for i in range(100000)]
    flat = [50000000] * 100000
    low = [1] * 100000
    zigzag = [100000000 if i % 2 == 0 else 1 for i in range(100000)]
    zagzig = [1 if i % 2 == 0 else 100000000 for i in range(100000)]
    print(f"[{minimum_operations(nums, target)}, {minimum_operations(ramp, flat)}, {minimum_operations(zigzag, zagzig)}, {minimum_operations(low, flat)}]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 20
        a = [1 + next_random(seed) % 10 for _ in range(n)]
        b = [1 + next_random(seed) % 10 for _ in range(n)]
        ops = minimum_operations(a, b)
        total += ops
        check = (check * 31 + ops * n + 1) % 1000000007
    print(f"3000 random pairs: operation sum {total}, checksum {check}")


main()
