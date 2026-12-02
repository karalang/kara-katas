# LeetCode #2593: Find Score of an Array After Marking All Elements --
# the ★ arm in Python, benched: the same sorted indices and marks and the
# same workload as score.kara.

def find_score(nums):
    n = len(nums)
    order = sorted(range(n), key=lambda i: (nums[i], i))
    marked = [False] * (n + 2)
    score = 0
    for i in order:
        if not marked[i + 1]:
            score += nums[i]
            marked[i] = marked[i + 1] = marked[i + 2] = True
    return score


seed = 2593


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def random_value():
    return wide() % 1000000 + 1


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
            check = (check * 31 + find_score(arrays[(start + i) % count]) + pass_) % 1000000007
    print(f"30 passes over 4 arrays of 100000 values: checksum {check}")


main()
