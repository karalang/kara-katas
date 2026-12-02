# LeetCode #2940: Find Building Where Alice and Bob Can Meet -- mirror of
# meet.kara (★): queries that must look right of `r` wait there; the
# buildings are walked from the right with a stack of the ones nothing
# nearer is as tall as, and a binary search finds the nearest taller one.


def leftmost_building_queries(heights, queries):
    n = len(heights)
    answer = [-1] * len(queries)
    waiting = [[] for _ in range(n)]
    for q, pair in enumerate(queries):
        l, r = min(pair), max(pair)
        if l == r or heights[l] < heights[r]:
            answer[q] = r
        else:
            waiting[r].append((heights[l], q))
    stack = []
    for r in range(n - 1, -1, -1):
        for needed, q in waiting[r]:
            lo, hi = 0, len(stack)
            while lo < hi:
                mid = (lo + hi) // 2
                if heights[stack[mid]] > needed:
                    lo = mid + 1
                else:
                    hi = mid
            if lo > 0:
                answer[q] = stack[lo - 1]
        while stack and heights[stack[-1]] <= heights[r]:
            stack.pop()
        stack.append(r)
    return answer


seed = 2940


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_case(n, top, q):
    heights = []
    for _ in range(n):
        a = next_random()
        b = next_random()
        heights.append(1 + (a * 32768 + b) % top)
    queries = []
    for _ in range(q):
        x = next_random() % n
        y = next_random() % n
        queries.append([x, y])
    return heights, queries


def fold(check, answers):
    for x in answers:
        check = (check * 31 + x + 2) % 1000000007
    return check


def fmt(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    a = leftmost_building_queries([6, 4, 8, 5, 2, 7], [[0, 1], [0, 3], [2, 4], [3, 4], [2, 2]])
    b = leftmost_building_queries([5, 3, 8, 2, 6, 1, 4, 6], [[0, 7], [3, 5], [5, 2], [3, 0], [1, 6]])
    print(f"{fmt(a)} {fmt(b)}")
    heights, queries = random_case(50000, 1000000000, 50000)
    wide = leftmost_building_queries(heights, queries)
    falling = [1000000000 - i for i in range(50000)]
    fallen = leftmost_building_queries(falling, queries)
    stuck = lambda answers: sum(1 for x in answers if x == -1)
    print(f"50000 queries: {stuck(wide)} with no meeting, checksum {fold(0, wide)}; falling: {stuck(fallen)} with no meeting, checksum {fold(0, fallen)}")
    check = 0
    none = 0
    for _ in range(3000):
        n = 1 + next_random() % 60
        top = [5, 1000000000][next_random() % 2]
        q = 1 + next_random() % 60
        heights, queries = random_case(n, top, q)
        answers = leftmost_building_queries(heights, queries)
        none += stuck(answers)
        check = fold(check, answers)
    print(f"3000 random cases: {none} with no meeting, checksum {check}")


main()
