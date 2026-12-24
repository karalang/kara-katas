#!/usr/bin/env python3
# LeetCode #3440 bench -- Python: the star arm
# (gaps plus the three largest gaps) on 200 random
# schedules from the LCG: 8000..12000 meetings, a
# gap of 0..9 before each, durations 1..10, and a
# trailing gap of 0..9. The checksum folds in each
# case's answer. Generation is inside the timed
# region.


def reschedule_meetings(event_time, start_time, end_time):
    n = len(start_time)
    if n == 0:
        return event_time
    gaps = [start_time[0]]
    for i in range(1, n):
        gaps.append(start_time[i] - end_time[i - 1])
    gaps.append(event_time - end_time[n - 1])
    top = []
    for i, g in enumerate(gaps):
        top.append((g, i))
        top.sort()
        if len(top) > 3:
            top.pop(0)
    best = top[-1][0]
    for i in range(n):
        duration = end_time[i] - start_time[i]
        merged = gaps[i] + duration + gaps[i + 1]
        fits_elsewhere = any(
            index != i and index != i + 1 and size >= duration
            for size, index in top
        )
        candidate = merged if fits_elsewhere else merged - duration
        if candidate > best:
            best = candidate
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3440
    check = 0
    for _case in range(200):
        seed, r = next_random(seed)
        n = 8000 + r % 4001
        starts = []
        ends = []
        at = 0
        for _i in range(n):
            seed, r = next_random(seed)
            start = at + r % 10
            seed, r = next_random(seed)
            end = start + 1 + r % 10
            starts.append(start)
            ends.append(end)
            at = end
        seed, r = next_random(seed)
        event = at + r % 10
        check = (check * 131 + reschedule_meetings(event, starts, ends)) % 1000000007
    print(f"200 queries: checksum {check}")


if __name__ == "__main__":
    main()
