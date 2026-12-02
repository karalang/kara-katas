# LeetCode #1968: Array With Elements Not Equal to Average of Neighbors -- the ★ arm in Python


def rearrange_array(nums):
    a = sorted(nums)
    i = 1
    while i + 1 < len(a):
        a[i], a[i + 1] = a[i + 1], a[i]
        i += 2
    return a


def valid(nums, a):
    if sorted(nums) != sorted(a):
        return False
    for i in range(1, len(a) - 1):
        if 2 * a[i] == a[i - 1] + a[i + 1]:
            return False
    return True


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def distinct(n, limit):
    pool = list(range(limit))
    for i in range(limit - 1, 0, -1):
        j = next_random() % (i + 1)
        pool[i], pool[j] = pool[j], pool[i]
    return pool[:n]


def verdict(nums):
    return "ok" if valid(nums, rearrange_array(nums)) else "bad"


def main():
    global seed
    print(f"{verdict([1, 2, 3, 4, 5])} {verdict([6, 2, 0, 9, 7])}")
    edges = [verdict([1, 2, 3]), verdict([3, 2, 1]), verdict([1, 3, 2, 4]), verdict([0, 5, 10, 15]), verdict([0, 100000, 50000])]
    print(" ".join(edges))
    seed = 1968
    n = 100000
    rising = list(range(n))
    falling = list(range(n - 1, -1, -1))
    random = distinct(n, 100001)
    print(f"the most: {verdict(rising)} {verdict(falling)} {verdict(random)}")
    good = 0
    for _ in range(3000):
        k = 3 + next_random() % 8
        nums = distinct(k, 21)
        if valid(nums, rearrange_array(nums)):
            good += 1
    print(f"3000 random cases: {good} valid")


main()
