# Bench for LeetCode #3709: the star arm on
# 200 trackers generated in the loop, each
# taking 5000 records with a query after
# every record -- 1000000 records and
# 1000000 queries in all. The LCG seeded
# 3709 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536
# -- continues across trackers. Each record
# advances time by 1 + draw % 1000 (times
# strictly increasing, as guaranteed) and
# scores 1 + (draw % 1000) * 1000000 + draw %
# 1000000 from two draws, in 1..1000000000;
# each query is a random subrange of [1,
# latest time]. Generation is inside the
# timed region for every implementation. The
# sink folds each answer with fold(check,
# ans), where fold(check, v) = (check * 131 +
# v) % 1000000007 -- ans is at most 5000 *
# 1000000000, so the fold is exact in i64 --
# and prints "200 cases: checksum N".
#

from bisect import bisect_left, bisect_right


class ExamTracker:
    def __init__(self):
        self.times = []
        self.prefix = [0]

    def record(self, time, score):
        self.times.append(time)
        self.prefix.append(
            self.prefix[-1] + score)

    def total_score(self, start, end):
        if start > end:
            return 0
        left = bisect_left(self.times, start)
        right = bisect_right(self.times, end)
        return (self.prefix[right]
                - self.prefix[left])


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3709)
    check = 0
    for _ in range(200):
        tracker = ExamTracker()
        time = 0
        for _ in range(5000):
            time += 1 + rng.next() % 1000
            score = (1 + (rng.next() % 1000)
                     * 1000000
                     + rng.next() % 1000000)
            tracker.record(time, score)
            start = 1 + rng.next() % time
            end = start + rng.next() % (
                time - start + 1)
            check = fold(
                check,
                tracker.total_score(start, end))
    print(f"200 cases: checksum {check}")


if __name__ == "__main__":
    main()
