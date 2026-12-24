#!/usr/bin/env python3
# LeetCode #3468 bench -- Python: the star arm (the
# feasible shifts are the intersection of the per-bound
# shift intervals) on 10 random cases of n = 100000
# (the constraint maximum) from the LCG. Each case
# draws a slack base in 0..49999, then per position an
# original value near 5 * 10^8 and a bound around it
# with slack base + 0..99 on each side, so the answer
# is about twice the base. The checksum folds in each
# answer.


def count_arrays(original, bounds):
    lo = max(b[0] - x for x, b in zip(original, bounds))
    hi = min(b[1] - x for x, b in zip(original, bounds))
    return max(0, hi - lo + 1)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3468
    check = 0
    for _case in range(10):
        seed, r = next_random(seed)
        base = r % 50000
        original = []
        bounds = []
        for _i in range(100000):
            seed, r = next_random(seed)
            x = 500000000 + r % 1000000
            original.append(x)
            seed, r = next_random(seed)
            a = base + r % 100
            seed, r = next_random(seed)
            c = base + r % 100
            bounds.append([x - a, x + c])
        check = (check * 131 + count_arrays(original, bounds)) % 1000000007
    print(f"10 random cases: checksum {check}")


if __name__ == "__main__":
    main()
