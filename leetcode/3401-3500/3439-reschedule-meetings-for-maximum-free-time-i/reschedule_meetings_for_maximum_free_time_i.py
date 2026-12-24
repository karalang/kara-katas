#!/usr/bin/env python3
# LeetCode #3439: Reschedule Meetings for Maximum
# Free Time I -- Python mirror of the star arm:
# the n + 1 free gaps around the meetings, and the
# maximum sum of k + 1 consecutive gaps by a running
# sliding-window sum. k outside 0..n is clamped.


def reschedule_meetings_for_maximum_free_time_i(event_time, k, start_time, end_time):
    gaps = []
    prev_end = 0
    for i in range(len(start_time)):
        gaps.append(start_time[i] - prev_end)
        prev_end = end_time[i]
    gaps.append(event_time - prev_end)
    width = max(0, min(k, len(start_time))) + 1
    window = sum(gaps[:width])
    best = window
    for i in range(width, len(gaps)):
        window += gaps[i] - gaps[i - width]
        if window > best:
            best = window
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = reschedule_meetings_for_maximum_free_time_i
    shown = [
        f(5, 1, [1, 3], [2, 5]),
        f(10, 1, [0, 2, 9], [1, 4, 10]),
        f(5, 2, [0, 1, 2, 3, 4], [1, 2, 3, 4, 5]),
        f(10, 0, [2, 5], [3, 7]),
        f(10, 2, [2, 5], [3, 7]),
        f(10, 5, [2, 5], [3, 7]),
        f(10, 1, [3], [5]),
        f(7, 0, [], []),
        f(6, 1, [0, 2, 4], [2, 4, 6]),
        f(10, 1, [0, 1, 5], [1, 5, 6]),
        f(100, 1, [40, 50], [41, 51]),
        f(10, 1, [0, 9], [1, 10]),
        f(10, 2, [0, 4, 9], [2, 6, 10]),
    ]
    print(" | ".join(str(x) for x in shown))
    # the big case: 10000 meetings, gap (7i) mod 5,
    # duration 1 + (3i) mod 4, trailing gap 3, k=100.
    big_start = []
    big_end = []
    cursor = 0
    for i in range(10000):
        cursor += (7 * i) % 5
        big_start.append(cursor)
        cursor += 1 + (3 * i) % 4
        big_end.append(cursor)
    print(f"big case: n=10000, k=100, answer {f(cursor + 3, 100, big_start, big_end)}")
    # 2000 random cases: 2..12 meetings, gaps 0..5,
    # durations 1..5, trailing gap 0..5, k in 1..n.
    seed = 3439
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 11
        start_time = []
        end_time = []
        at = 0
        for _i in range(n):
            seed, r = next_random(seed)
            at += r % 6
            start_time.append(at)
            seed, r = next_random(seed)
            at += 1 + r % 5
            end_time.append(at)
        seed, r = next_random(seed)
        event_time = at + r % 6
        seed, r = next_random(seed)
        k = 1 + r % n
        check = (check * 131 + f(event_time, k, start_time, end_time)) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
