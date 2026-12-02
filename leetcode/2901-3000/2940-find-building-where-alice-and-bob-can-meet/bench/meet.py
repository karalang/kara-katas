# LeetCode #2940 bench -- mirror of meet.kara: queries that must look
# right of `r` wait there; the buildings are walked from the right with a
# stack of the ones nothing nearer is as tall as, and a binary search
# finds the nearest taller one.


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


def main():
    count, rounds = 10, 8
    cases = []
    for _ in range(count):
        heights = []
        for _ in range(50000):
            a = next_random()
            b = next_random()
            heights.append(1 + (a * 32768 + b) % 1000000000)
        queries = []
        for _ in range(50000):
            x = next_random() % 50000
            y = next_random() % 50000
            queries.append([x, y])
        cases.append((heights, queries))
    check = 0
    for rnd in range(rounds):
        for heights, queries in cases:
            for x in leftmost_building_queries(heights, queries):
                check = (check * 31 + x + 2 + rnd) % 1000000007
    print(f"{count} cases of 50000, {rounds} rounds: checksum {check}")


main()
