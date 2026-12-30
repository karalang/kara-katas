# LeetCode #3709: Design Exam Scores Tracker
# -- the star arm mirrored in Python.
# record(time, score) adds an exam, record
# times strictly increasing; total_score
# (start, end) sums the scores with start <=
# time <= end, or 0 if there are none. The
# times are already sorted, so the arm keeps
# them beside a prefix array with a leading 0
# sentinel (prefix[k] = sum of the first k
# scores); record appends and extends the
# prefix, and a query binary-searches both
# inclusive bounds with bisect and subtracts
# prefix entries. The output is byte-identical
# to the Kara arms.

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


def run_generated(rng, records, max_gap):
    tracker = ExamTracker()
    time = 0
    check = 0
    for i in range(records):
        time += 1 + rng.next() % max_gap
        score = (1 + (rng.next() % 1000)
                 * 1000000
                 + rng.next() % 1000000)
        tracker.record(time, score)
        if i % 5 == 4 or i == records - 1:
            start = 1 + rng.next() % time
            end = start + rng.next() % (
                time - start + 1)
            check = fold(
                check,
                tracker.total_score(start, end))
    check = fold(check,
                 tracker.total_score(1, time))
    check = fold(
        check, tracker.total_score(time, time))
    check = fold(
        check,
        tracker.total_score(time + 1,
                            time + 100))
    return check


def main():
    shown = []
    tracker = ExamTracker()
    tracker.record(1, 98)
    shown.append(tracker.total_score(1, 1))
    tracker.record(5, 99)
    shown.append(tracker.total_score(1, 3))
    shown.append(tracker.total_score(1, 5))
    shown.append(tracker.total_score(3, 4))
    shown.append(tracker.total_score(2, 5))
    single = ExamTracker()
    shown.append(single.total_score(1, 10))
    single.record(10, 7)
    shown.append(single.total_score(1, 9))
    shown.append(single.total_score(10, 10))
    shown.append(single.total_score(11, 20))
    shown.append(single.total_score(1, 100))
    gaps = ExamTracker()
    gaps.record(2, 10)
    gaps.record(4, 20)
    gaps.record(9, 30)
    gaps.record(10, 40)
    shown.append(gaps.total_score(2, 10))
    shown.append(gaps.total_score(3, 9))
    shown.append(gaps.total_score(4, 4))
    shown.append(gaps.total_score(5, 8))
    shown.append(gaps.total_score(1, 2))
    shown.append(gaps.total_score(10, 10))
    large = ExamTracker()
    large.record(1, 1000000000)
    large.record(1000000000, 1000000000)
    shown.append(
        large.total_score(1, 1000000000))
    shown.append(
        large.total_score(2, 999999999))
    shown.append(large.total_score(
        1000000000, 1000000000))
    shown.append(large.total_score(5, 1))
    print(" ".join(str(v) for v in shown))
    rng = Lcg(3709)
    big = 0
    for _ in range(20):
        big = fold(big,
                   run_generated(rng, 400, 1000))
    print(f"big case: checksum {big}")
    rng = Lcg(3709)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     run_generated(rng, 40, 20))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
