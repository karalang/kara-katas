#!/usr/bin/env python3
# LeetCode #3466 bench -- Python: the star arm (the
# three-state Kadane DP) on 200 random cases of
# n = 100000 from the LCG, values in -1000..1000,
# lane1 drawn before lane2 in each case. The checksum
# folds in each answer, negative-safe.


def max_coins(lane1, lane2):
    s0 = s1 = s2 = -4 * 10**18
    answer = s0
    for x, y in zip(lane1, lane2):
        s0, s1, s2 = (x + max(0, s0),
                      y + max(0, s0, s1),
                      x + max(s1, s2))
        answer = max(answer, s0, s1, s2)
    return answer


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3466
    check = 0
    for _case in range(200):
        lane1 = []
        for _i in range(100000):
            seed, r = next_random(seed)
            lane1.append(r % 2001 - 1000)
        lane2 = []
        for _i in range(100000):
            seed, r = next_random(seed)
            lane2.append(r % 2001 - 1000)
        check = ((check * 131 + max_coins(lane1, lane2))
                 % 1000000007 + 1000000007) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
