#!/usr/bin/env python3
# LeetCode #3468: Find the Number of Copy Arrays --
# Python mirror of the star arm: a copy is the original
# shifted by one constant, each bound constrains that
# shift to an interval, and the answer is the size of
# the intersection of all the intervals.


def count_arrays(original, bounds):
    lo = max(b[0] - x for x, b in zip(original, bounds))
    hi = min(b[1] - x for x, b in zip(original, bounds))
    return max(0, hi - lo + 1)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# A random case within the constraints: n in 2..30 and
# original values in 20..39. One case in four draws its
# bounds independently (lo in 1..40, width in 0..5), so
# usually no copy fits; the rest draw a shift in
# -10..10 and a slack base in 0..5, then set each bound
# around the shifted original with slack base + 0..2 on
# each side, so at least that shift fits.
def random_case(seed):
    seed, r = next_random(seed)
    n = 2 + r % 29
    seed, r = next_random(seed)
    mode = r % 4
    original = []
    bounds = []
    if mode == 0:
        for _ in range(n):
            seed, r = next_random(seed)
            original.append(20 + r % 20)
            seed, r = next_random(seed)
            lo = 1 + r % 40
            seed, r = next_random(seed)
            bounds.append([lo, lo + r % 6])
    else:
        seed, r = next_random(seed)
        shift = r % 21 - 10
        seed, r = next_random(seed)
        base = r % 6
        for _ in range(n):
            seed, r = next_random(seed)
            x = 20 + r % 20
            original.append(x)
            seed, r = next_random(seed)
            a = base + r % 3
            seed, r = next_random(seed)
            c = base + r % 3
            bounds.append([x + shift - a, x + shift + c])
    return seed, original, bounds


def main():
    shown = [
        count_arrays([1, 2, 3, 4], [[1, 2], [2, 3], [3, 4], [4, 5]]),
        count_arrays([1, 2, 3, 4], [[1, 10], [2, 9], [3, 8], [4, 7]]),
        count_arrays([1, 2, 1, 2], [[1, 1], [2, 3], [3, 3], [2, 3]]),
        count_arrays([5, 5], [[5, 5], [5, 5]]),
        count_arrays([5, 6], [[5, 5], [7, 7]]),
        count_arrays([10, 10], [[1, 100], [1, 100]]),
        count_arrays([4, 3, 2, 1], [[4, 5], [3, 4], [2, 3], [1, 2]]),
        count_arrays([7, 7, 7], [[5, 9], [6, 8], [7, 7]]),
        count_arrays([1000000000, 1], [[999999999, 1000000000], [1, 2]]),
        count_arrays([1, 1000000000], [[1, 2], [1, 1000000000]]),
        count_arrays([1, 2, 3], [[1, 10], [2, 11], [100, 100]]),
        count_arrays([3, 1, 3, 1], [[2, 4], [1, 2], [2, 4], [1, 2]]),
        count_arrays([2, 4], [[1, 3], [3, 5]]),
        count_arrays([5, 9, 4], [[5, 5], [9, 9], [4, 4]]),
        count_arrays([5, 9, 4], [[1, 5], [5, 9], [1, 4]]),
        count_arrays([1000000000, 1000000000],
                     [[999999000, 1000000000], [999999000, 1000000000]]),
    ]
    print(" | ".join(str(x) for x in shown))
    # the big line: n = 10000 (the bench runs the
    # constraint maximum, 100000; the harness big case
    # stays smaller so the brute arm candidate scan
    # remains tractable),
    # original[i] = 500000 + ((i * 2654435761) % 1000),
    # bounds[i] = [original[i] - (3 + i % 97),
    #              original[i] + (4 + (i * 31) % 89)],
    # so the tightest slacks are 3 and 4 and the answer
    # is 3 + 4 + 1 = 8.
    original = []
    bounds = []
    for i in range(10000):
        x = 500000 + (i * 2654435761) % 1000
        original.append(x)
        bounds.append([x - (3 + i % 97), x + (4 + (i * 31) % 89)])
    print(f"big case: {count_arrays(original, bounds)}")
    # 2000 random cases from the LCG, as random_case above;
    # the checksum folds in each answer.
    seed = 3468
    check = 0
    for _ in range(2000):
        seed, original, bounds = random_case(seed)
        check = fold_check(check, count_arrays(original, bounds))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
