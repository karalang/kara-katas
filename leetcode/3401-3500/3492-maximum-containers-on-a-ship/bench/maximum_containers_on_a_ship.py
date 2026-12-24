#!/usr/bin/env python3
# LeetCode #3492 bench -- Python: the star arm (the
# closed form min(n * n, max_weight // w)) on
# 5,000,000 random queries (n in 1..=1000, w in
# 1..=1000, max_weight = 1 + 30517 * r for a draw r
# in 0..32767, so up to 999950540) from the LCG
# (seed 3492). Generation is inside the timed
# region; the LCG step is inlined so the Python
# mirror finishes in seconds. The checksum folds in
# each answer.


def max_containers(n, w, max_weight):
    return min(n * n, max_weight // w)


def main():
    seed = 3492
    check = 0
    for _case in range(5000000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        n = 1 + (seed // 65536) % 1000
        seed = (seed * 1103515245 + 12345) % 2147483648
        w = 1 + (seed // 65536) % 1000
        seed = (seed * 1103515245 + 12345) % 2147483648
        max_weight = 1 + (seed // 65536) * 30517
        check = (check * 131 + max_containers(n, w, max_weight)) % 1000000007
    print(f"5000000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
