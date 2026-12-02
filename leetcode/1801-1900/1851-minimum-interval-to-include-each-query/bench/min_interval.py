# LeetCode #1851: Minimum Interval to Include Each Query -- the bench in
# Python: the ★ arm, `heapq` as the queue, over 20 calls, each on the first
# 50000 to 99999 of one list of 10^5 intervals, with ends up to 10^7 and
# lengths up to 10^5, and on 5 * 10^4 queries from one list of 10^5, both
# built once, each call's count of intervals and the place of its queries
# drawn from the checksum so far. Each call is handed its own copy of its
# intervals and queries.
import heapq


def min_interval(intervals, queries):
    by_left = sorted((v[0], v[1]) for v in intervals)
    asked = sorted(range(len(queries)), key=lambda q: queries[q])
    open_ = []
    answer = [-1] * len(queries)
    nxt = 0
    for q in asked:
        at = queries[q]
        while nxt < len(by_left) and by_left[nxt][0] <= at:
            left, right = by_left[nxt]
            heapq.heappush(open_, (right - left + 1, right))
            nxt += 1
        while open_ and open_[0][1] < at:
            heapq.heappop(open_)
        if open_:
            answer[q] = open_[0][0]
    return answer


seed = 1851


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


intervals = []
for _ in range(100000):
    left = 1 + wide_random() % 10000000
    intervals.append([left, min(left + wide_random() % 100000, 10000000)])
queries = [1 + wide_random() % 10000000 for _ in range(100000)]
check = 0
for call in range(20):
    n = 50000 + (check + call) % 50000
    start = (check * 7 + call) % 50000
    answer = min_interval([v[:] for v in intervals[0:n]], queries[start:start + 50000])
    for a in answer:
        check = (check * 31 + a + 1) % 1000000007
print(f"20 calls: checksum {check}")
