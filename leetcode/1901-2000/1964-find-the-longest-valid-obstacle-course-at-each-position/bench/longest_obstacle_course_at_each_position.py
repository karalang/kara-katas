# LeetCode #1964 bench: ten lists of 10^5 random heights of 1 to 10^7
# drawn once; then 50 calls of the ★ arm, each on the list the checksum so
# far picks, the answer folded into the checksum.


def longest_obstacle_course_at_each_position(obstacles):
    # `tails[k]` is the smallest last height of a course of `k + 1`
    # obstacles so far; each obstacle goes after the courses whose last
    # height is at most its own, found by a binary search for the first
    # tail above it, which it replaces or which it adds
    tails = []
    answer = []
    for x in obstacles:
        lo, hi = 0, len(tails)
        while lo < hi:
            mid = (lo + hi) // 2
            if tails[mid] <= x:
                lo = mid + 1
            else:
                hi = mid
        if lo == len(tails):
            tails.append(x)
        else:
            tails[lo] = x
        answer.append(lo + 1)
    return answer


seed = 1964


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for _ in range(10):
    o = []
    for _ in range(100000):
        hi = next_random()
        o.append(1 + (hi * 32768 + next_random()) % 10000000)
    lists.append(o)
check = 0
for _ in range(50):
    a = longest_obstacle_course_at_each_position(lists[check % 10])
    for x in a:
        check = (check * 31 + x) % 1000000007
print(f"50 calls: checksum {check}")
