# LeetCode #3375 -- the Python mirror of the ★ arm: a value below k means it
# cannot be done; otherwise every distinct value above k takes one
# operation, so the answer is how many there are, counted in a set.


def min_operations(nums, k):
    if any(x < k for x in nums):
        return -1
    above = set(x for x in nums if x > k)
    return len(above)


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [
        ([5, 2, 5, 4, 5], 2),
        ([2, 1, 2], 2),
        ([9, 7, 5, 3], 1),
        ([7], 7),
        ([4, 4, 4], 4),
        ([3, 3], 2),
    ]
    print(show([min_operations(nums, k) for nums, k in examples]))
    down = list(range(100, 0, -1))
    same = [100] * 100
    up = list(range(1, 101))
    print(show([min_operations(down, 1), min_operations(same, 100), min_operations(up, 50)]))
    seed = [3375]
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 100
        top = next_random(seed) % 31
        k = 1 + next_random(seed) % 70
        nums = [k + next_random(seed) % (top + 1) for _ in range(n)]
        if next_random(seed) % 3 == 0:
            at = next_random(seed) % n
            nums[at] = 1 + next_random(seed) % k
        got = min_operations(nums, k)
        total += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
