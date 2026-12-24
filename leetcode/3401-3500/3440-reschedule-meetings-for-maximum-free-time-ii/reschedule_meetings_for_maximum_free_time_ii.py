#!/usr/bin/env python3
# LeetCode #3440: Reschedule Meetings for Maximum
# Free Time II -- Python mirror of the star arm:
# gaps plus the three largest gaps. Removing
# meeting i merges its two neighbouring gaps and
# its own span into one free stretch; that stretch
# stays wholly free exactly when the meeting fits
# into some other gap, and the three largest gaps
# answer that for every meeting, since at most two
# of them are its neighbours. Otherwise the meeting
# goes back into the merged stretch, leaving the
# two neighbouring gaps joined.


def reschedule_meetings_for_maximum_free_time_ii(event_time, start_time, end_time):
    n = len(start_time)
    if n == 0:
        # outside the constraints: the whole event is free
        return event_time
    gaps = [start_time[0]]
    for i in range(1, n):
        gaps.append(start_time[i] - end_time[i - 1])
    gaps.append(event_time - end_time[n - 1])
    # The three largest gaps as (size, index) pairs,
    # kept sorted by pushing each gap in and dropping
    # the smallest whenever a fourth arrives.
    top = []
    for i, g in enumerate(gaps):
        top.append((g, i))
        top.sort()
        if len(top) > 3:
            top.pop(0)
    # Moving nothing is allowed, so the largest gap
    # is always achievable.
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


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = reschedule_meetings_for_maximum_free_time_ii
    shown = [
        f(5, [1, 3], [2, 5]),
        f(10, [0, 7, 9], [1, 8, 10]),
        f(10, [0, 3, 7, 9], [1, 4, 8, 10]),
        f(5, [0, 1, 2, 3, 4], [1, 2, 3, 4, 5]),
        f(10, [3], [5]),
        f(7, [], []),
        f(10, [0, 2, 9], [1, 3, 10]),
        f(20, [0, 5, 15], [4, 6, 16]),
        f(10, [2, 6], [4, 7]),
        f(10, [0, 2, 4], [2, 4, 6]),
        f(30, [0, 20], [1, 21]),
        f(12, [3, 7], [6, 10]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case: 250 meetings, gap (i * 7) % 11
    # before meeting i, duration 1 + (i * 13) % 7,
    # and a trailing gap of 5.
    big_start = []
    big_end = []
    cursor = 0
    for i in range(250):
        start = cursor + (i * 7) % 11
        end = start + 1 + (i * 13) % 7
        big_start.append(start)
        big_end.append(end)
        cursor = end
    big_event = cursor + 5
    print(f"big case: event {big_event}, answer {f(big_event, big_start, big_end)}")
    # 2000 random cases: 2..9 meetings, a gap of
    # 0..5 before each, durations 1..5, and a
    # trailing gap of 0..5, so packed meetings,
    # exact fits and meetings too long for every
    # other gap all occur.
    seed = 3440
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 8
        starts = []
        ends = []
        at = 0
        for _i in range(n):
            seed, r = next_random(seed)
            start = at + r % 6
            seed, r = next_random(seed)
            end = start + 1 + r % 5
            starts.append(start)
            ends.append(end)
            at = end
        seed, r = next_random(seed)
        event = at + r % 6
        check = fold_check(check, f(event, starts, ends))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
