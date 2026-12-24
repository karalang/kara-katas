#!/usr/bin/env python3
# LeetCode #2345 bench -- Python: the star arm (base intervals
# sorted by left edge ascending, right edge descending, a stack
# of furthest-reaching right edges deciding visibility) on 100
# cases of 5000 peaks from the LCG, x and y in 1..20000.


def visible_mountains(peaks):
    intervals = sorted((x - y, -(x + y)) for x, y in peaks)
    stack = []
    count = 0
    for i, (_, neg_right) in enumerate(intervals):
        right = -neg_right
        duplicate = (i + 1 < len(intervals) and intervals[i + 1] == intervals[i]) or (
            i > 0 and intervals[i - 1] == intervals[i]
        )
        if not stack or right > stack[-1]:
            stack.append(right)
            if not duplicate:
                count += 1
    return count


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2345
    check = 0
    for _ in range(100):
        peaks = []
        for _ in range(5000):
            seed, r = next_random(seed)
            x = 1 + r % 20000
            seed, r = next_random(seed)
            y = 1 + r % 20000
            peaks.append([x, y])
        got = visible_mountains(peaks)
        check = (check * 131 + got) % 1000000007
    print(f"100 cases of 5000 peaks: checksum {check}")


if __name__ == "__main__":
    main()
