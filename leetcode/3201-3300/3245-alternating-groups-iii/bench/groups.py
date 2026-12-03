# LeetCode #3245 benchmark -- the breaks in a sorted list and two
# Fenwick trees over run lengths, as in groups.kara.
from bisect import bisect_left, bisect_right, insort


class Runs:
    def __init__(self, n):
        self.n = n
        self.count = [0] * (n + 1)
        self.total = [0] * (n + 1)

    def add(self, length, sign):
        i = length
        while i <= self.n:
            self.count[i] += sign
            self.total[i] += sign * length
            i += i & -i

    def prefix(self, length):
        i = length
        c = t = 0
        while i > 0:
            c += self.count[i]
            t += self.total[i]
            i -= i & -i
        return c, t

    def groups(self, size):
        all_c, all_t = self.prefix(self.n)
        short_c, short_t = self.prefix(size - 1)
        return (all_t - short_t) - (size - 1) * (all_c - short_c)


def gap(n, a, b):
    return n if a == b else (b - a + n) % n


def neighbours(breaks, p):
    k = bisect_left(breaks, p)
    before = breaks[k - 1] if k > 0 else breaks[-1]
    k = bisect_right(breaks, p)
    after = breaks[k] if k < len(breaks) else breaks[0]
    return before, after


def set_break(breaks, runs, n, p, on):
    if on:
        if not breaks:
            runs.add(n, 1)
        else:
            before, after = neighbours(breaks, p)
            runs.add(gap(n, before, after), -1)
            runs.add(gap(n, before, p), 1)
            runs.add(gap(n, p, after), 1)
        insort(breaks, p)
    else:
        breaks.pop(bisect_left(breaks, p))
        if not breaks:
            runs.add(n, -1)
        else:
            before, after = neighbours(breaks, p)
            runs.add(gap(n, before, p), -1)
            runs.add(gap(n, p, after), -1)
            runs.add(gap(n, before, after), 1)


def number_of_alternating_groups(colors, queries):
    n = len(colors)
    colors = list(colors)
    breaks = []
    runs = Runs(n)
    for i in range(n):
        if colors[i] == colors[(i + 1) % n]:
            set_break(breaks, runs, n, i, True)
    answer = []
    for q in queries:
        if q[0] == 1:
            answer.append(n if not breaks else runs.groups(q[1]))
        else:
            i, c = q[1], q[2]
            if colors[i] != c:
                left = (i + n - 1) % n
                was_left = colors[left] == colors[i]
                was_right = colors[i] == colors[(i + 1) % n]
                colors[i] = c
                set_break(breaks, runs, n, left, not was_left)
                set_break(breaks, runs, n, i, not was_right)
    return answer


seed = 3245


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def bench_case(n, count):
    # an alternating circle with about one tile in 64 flipped, then
    # count queries, a count or a recolouring on a coin flip; a size
    # from 3 to 202, a tile and a colour at random
    colors = [(i + (1 if next_random() % 64 == 0 else 0)) % 2 for i in range(n)]
    queries = []
    for _ in range(count):
        if next_random() % 2 == 0:
            queries.append([1, 3 + next_random() % 200])
        else:
            i = next_random() % n
            queries.append([2, i, next_random() % 2])
    return colors, queries


def main():
    # 10 cases of 50000 tiles and 50000 queries, the constraints' most:
    # a nearly alternating circle, a count of groups of size 3 to 202 or
    # a recolouring on a coin flip; all drawn before any is answered
    cases = [bench_case(50000, 50000) for _ in range(10)]
    counts = total = check = 0
    for colors, queries in cases:
        for a in number_of_alternating_groups(colors, queries):
            counts += 1
            total += a
            check = (check * 31 + a) % 1000000007
    print(f"10 cases of 50000 tiles and 50000 queries: {counts} counts, sum {total}, checksum {check}")


main()
