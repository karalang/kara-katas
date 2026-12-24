#!/usr/bin/env python3
# LeetCode #3439 bench -- Python: the star arm
# (gaps plus a sliding window) on 200 queries from
# the LCG, each with 20000 meetings: one draw per
# meeting gives a gap of r mod 6 and a duration of
# 1 + (r / 6) mod 5, then a trailing gap and k in
# 1..n. The checksum folds in each answer.
# Generation is inside the timed region.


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
    seed = 3439
    check = 0
    for _q in range(200):
        start_time = []
        end_time = []
        at = 0
        for _i in range(20000):
            seed, r = next_random(seed)
            at += r % 6
            start_time.append(at)
            at += 1 + (r // 6) % 5
            end_time.append(at)
        seed, r = next_random(seed)
        event_time = at + r % 6
        seed, r = next_random(seed)
        k = 1 + r % 20000
        got = reschedule_meetings_for_maximum_free_time_i(
            event_time, k, start_time, end_time
        )
        check = (check * 131 + got) % 1000000007
    print(f"200 queries: checksum {check}")


if __name__ == "__main__":
    main()
