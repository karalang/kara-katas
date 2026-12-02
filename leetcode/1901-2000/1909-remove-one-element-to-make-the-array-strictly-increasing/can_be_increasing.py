# LeetCode #1909: Remove One Element to Make the Array Strictly Increasing --
# the ★ arm in Python


def can_be_increasing(nums):
    dropped = False
    last = nums[0]
    for i in range(1, len(nums)):
        if nums[i] > last:
            last = nums[i]
            continue
        if dropped:
            return False
        dropped = True
        if i < 2 or nums[i] > nums[i - 2]:
            last = nums[i]
    return True


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(b):
    return "true" if b else "false"


def main():
    print(f"{show(can_be_increasing([1, 2, 10, 5, 7]))} {show(can_be_increasing([2, 3, 1, 2]))} {show(can_be_increasing([1, 1, 1]))}")
    edges = [[1, 2], [2, 1], [1, 1], [1, 2, 3], [3, 2, 1], [10, 1, 2, 3], [1, 2, 3, 0], [1, 2, 1, 2], [1, 5, 2, 6], [1, 2, 9, 3, 4], [1, 4, 2, 3], [4, 5, 1, 2]]
    print(" ".join(show(can_be_increasing(e)) for e in edges))
    rising = list(range(1, 1001))
    spike = [1000 if v == 500 else v for v in range(1, 1001)]
    swapped = [301 if v == 300 else 300 if v == 301 else v for v in range(1, 1001)]
    falling = list(range(1000, 0, -1))
    steps = [i - i // 100 + 1 for i in range(1000)]
    print(f"the most: {show(can_be_increasing(rising))} {show(can_be_increasing(spike))} {show(can_be_increasing(swapped))} {show(can_be_increasing(falling))} {show(can_be_increasing(steps))}")
    seed = [1909]
    yes = 0
    check = 0
    for c in range(3000):
        n = 2 + next_random(seed) % 7
        if c % 2 == 0:
            nums = [i * 3 + 1 for i in range(n)]
        else:
            nums = [1 + next_random(seed) % 6 for _ in range(n)]
        if c % 2 == 0:
            at = next_random(seed) % n
            nums[at] = 1 + next_random(seed) % (3 * n)
        ok = can_be_increasing(nums)
        if ok:
            yes += 1
        check = (check * 31 + (2 if ok else 1) + nums[0]) % 1000000007
    print(f"3000 random cases: {yes} that can rise, checksum {check}")


main()
