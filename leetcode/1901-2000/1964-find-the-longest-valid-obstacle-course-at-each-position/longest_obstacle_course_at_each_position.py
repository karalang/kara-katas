# LeetCode #1964: Find the Longest Valid Obstacle Course at Each Position -- the ★ arm in Python


def longest_obstacle_course_at_each_position(obstacles):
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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(v):
    check = 0
    for x in v:
        check = (check * 31 + x) % 1000000007
    return check


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    global seed
    examples = [[1, 2, 3, 2], [2, 2, 1], [3, 1, 5, 6, 4, 2]]
    print(" ".join(show(longest_obstacle_course_at_each_position(e)) for e in examples))
    edges = [[5], [1, 1, 1, 1], [4, 3, 2, 1], [1, 3, 2, 2]]
    print(" ".join(show(longest_obstacle_course_at_each_position(e)) for e in edges))
    seed = 1964
    n = 100000
    rising = [1 + i * 100 for i in range(n)]
    falling = [10000000 - i * 100 for i in range(n)]
    random = []
    for _ in range(n):
        a = next_random()
        b = next_random()
        random.append(1 + (a * 32768 + b) % 10000000)
    parts = []
    for o in [rising, falling, random]:
        a = longest_obstacle_course_at_each_position(o)
        parts.append(f"{a[-1]}/{fold(a)}")
    print(f"the most: {' '.join(parts)}")
    check = 0
    longest = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        o = [1 + next_random() % 5 for _ in range(n)]
        a = longest_obstacle_course_at_each_position(o)
        longest = max(longest, max(a))
        check = (check * 31 + fold(a)) % 1000000007
    print(f"3000 random cases: longest {longest}, checksum {check}")


main()
