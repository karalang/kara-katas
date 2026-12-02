# LeetCode #1851: Minimum Interval to Include Each Query -- the ★ arm in
# Python, with `heapq` as the queue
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


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def pairs(v):
    return [[v[2 * i], v[2 * i + 1]] for i in range(len(v) // 2)]


def main():
    global seed
    print(f"{min_interval(pairs([1, 4, 2, 4, 3, 6, 4, 4]), [2, 3, 4, 5])} {min_interval(pairs([2, 3, 2, 5, 1, 8, 20, 25]), [2, 19, 5, 22])}")
    print(f"{min_interval(pairs([3, 5, 9, 12]), [1, 7, 20])} {min_interval(pairs([1, 100, 50, 50]), [50, 51])} {min_interval(pairs([2, 6, 2, 6]), [4])} {min_interval(pairs([4, 9, 1, 3]), [4, 9, 3, 1])} {min_interval(pairs([1, 2]), [2, 2])} {min_interval(pairs([1, 1, 10000000, 10000000, 1, 10000000]), [1, 10000000, 5])}")
    seed = 1851
    short = []
    long = []
    for _ in range(100000):
        left = 1 + wide_random() % 10000000
        short.append([left, min(left + wide_random() % 10000, 10000000)])
        a = 1 + wide_random() % 10000000
        b = 1 + wide_random() % 10000000
        long.append([min(a, b), max(a, b)])
    queries = [1 + wide_random() % 10000000 for _ in range(100000)]
    print(f"the most: {sum(min_interval(short, queries))} {sum(min_interval(long, queries))}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        intervals = []
        for _ in range(n):
            a = 1 + next_random() % 20
            b = 1 + next_random() % 20
            intervals.append([min(a, b), max(a, b)])
        m = 1 + next_random() % 8
        asked = [next_random() % 22 for _ in range(m)]
        for a in min_interval(intervals, asked):
            check = (check * 31 + a + 1) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
