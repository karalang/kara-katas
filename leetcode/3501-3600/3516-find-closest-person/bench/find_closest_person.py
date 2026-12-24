#!/usr/bin/env python3
# LeetCode #3516 bench -- Python: the star
# arm (compare |x - z| with |y - z|; the
# smaller wins, equality ties) on
# 2000000 random triples, each coordinate
# in 1..=100, from the LCG (seed 3516).
# The arm itself is O(1), so the workload
# is millions of triples and generation
# (three LCG draws per triple) is inside
# the timed region for every
# implementation. The checksum folds in
# each answer.


def find_closest_person(x, y, z):
    d1 = abs(x - z)
    d2 = abs(y - z)
    if d1 < d2:
        return 1
    if d2 < d1:
        return 2
    return 0


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3516
    check = 0
    for _case in range(2000000):
        seed, r = next_random(seed)
        x = 1 + r % 100
        seed, r = next_random(seed)
        y = 1 + r % 100
        seed, r = next_random(seed)
        z = 1 + r % 100
        got = find_closest_person(x, y, z)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"2000000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
