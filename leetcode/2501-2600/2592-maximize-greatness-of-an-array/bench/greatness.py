# LeetCode #2592: Maximize Greatness of an Array -- the ★ arm in Python,
# benched: the same sort and two pointers and the same workload as
# greatness.kara.

def maximize_greatness(nums):
    s = sorted(nums)
    j = 0
    for x in s:
        if x > s[j]:
            j += 1
    return j


seed = 2592


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def random_value():
    return wide() % 1000


def main():
    arrays = [[random_value() for _ in range(100000)] for _ in range(4)]
    count = len(arrays)
    check = 0
    for pass_ in range(30):
        for a in range(count):
            at = wide() % 100000
            arrays[a][at] = random_value()
        start = check % count
        for i in range(count):
            check = (check * 31 + maximize_greatness(arrays[(start + i) % count]) + pass_) % 1000000007
    print(f"30 passes over 4 arrays of 100000 values: checksum {check}")


main()
