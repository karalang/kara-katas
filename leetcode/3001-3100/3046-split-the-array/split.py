# LeetCode #3046 -- the ★ arm's mirror: the array splits exactly when
# no number is counted more than twice.


def is_possible_to_split(nums):
    counts = {}
    for x in nums:
        counts[x] = counts.get(x, 0) + 1
    return all(c <= 2 for c in counts.values())


def fmt(b):
    return "true" if b else "false"


seed = 3046


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{fmt(is_possible_to_split([1, 1, 2, 2, 3, 4]))} {fmt(is_possible_to_split([1, 1, 1, 1]))}")
    twice = [1 + i % 50 for i in range(100)]
    thrice = list(twice)
    thrice[49] = 1
    print(f"{fmt(is_possible_to_split(twice))} {fmt(is_possible_to_split(thrice))}")
    yes = 0
    check = 0
    for _ in range(20000):
        n = 2 * (1 + nr() % 50)
        top = [10, 40, 100][nr() % 3]
        nums = [1 + nr() % top for _ in range(n)]
        split = is_possible_to_split(nums)
        if split:
            yes += 1
        check = (check * 31 + (n if split else 1)) % 1000000007
    print(f"20000 random arrays: {yes} can be split, checksum {check}")


main()
