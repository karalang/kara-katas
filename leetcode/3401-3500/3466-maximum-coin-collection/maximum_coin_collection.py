#!/usr/bin/env python3
# LeetCode #3466: Maximum Coin Collection -- Python
# mirror of the star arm: a three-state Kadane DP
# (lane1 with 0 switches, lane2 with 1, lane1 again
# with 2), a fresh start allowed in lane1 or, by
# switching on entry, in lane2 at every mile.


def max_coins(lane1, lane2):
    s0 = s1 = s2 = -4 * 10**18
    answer = s0
    for x, y in zip(lane1, lane2):
        s0, s1, s2 = (x + max(0, s0),
                      y + max(0, s0, s1),
                      x + max(s1, s2))
        answer = max(answer, s0, s1, s2)
    return answer


def fold_check(check, got):
    return ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# A random case: n in 1..8, values in -10..10 in each
# lane (negatives and zeros are common), lane1 first.
def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 8
    lane1 = []
    for _ in range(n):
        seed, r = next_random(seed)
        lane1.append(r % 21 - 10)
    lane2 = []
    for _ in range(n):
        seed, r = next_random(seed)
        lane2.append(r % 21 - 10)
    return seed, lane1, lane2


def main():
    shown = [
        max_coins([1, -2, -10, 3], [-5, 10, 0, 1]),
        max_coins([1, -1, -1, -1], [0, 3, 4, -5]),
        max_coins([-5, -4, -3], [-1, 2, 3]),
        max_coins([-3, -3, -3], [9, -2, 4]),
        max_coins([-10], [-2]),
        max_coins([7], [-3]),
        max_coins([0, 0, 0], [0, 0, 0]),
        max_coins([-5, -1, -4], [-2, -6, -3]),
        max_coins([5, -100, 5], [5, -100, 5]),
        max_coins([5, -1, 5], [-100, -100, -100]),
        max_coins([1, 100, 1], [-100, -100, -100]),
        max_coins([-100, 100, -100], [100, -100, 100]),
        max_coins([3, -2, 3], [-2, 10, -2]),
        max_coins([1000000000, 1000000000], [-1000000000, 1000000000]),
        max_coins([-1000000000, -1000000000], [1000000000, 1000000000]),
        max_coins([2, -3, 2, -3, 2], [-3, 2, -3, 2, -3]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: n = 100000 (the constraint maximum),
    # lane1[i] = ((i * 2654435761) % 2001) - 1000 - 10 * i
    # and lane2[i] = (((i + 7777) * 2246822519) % 2001)
    # - 1000 - 10 * i, so both lanes decay through zero
    # after about a hundred miles.
    lane1 = [((i * 2654435761) % 2001) - 1000 - 10 * i
             for i in range(100000)]
    lane2 = [(((i + 7777) * 2246822519) % 2001) - 1000 - 10 * i
             for i in range(100000)]
    print(f"big case: {max_coins(lane1, lane2)}")
    # 2000 random cases from the LCG, as random_case above.
    seed = 3466
    check = 0
    for _ in range(2000):
        seed, lane1, lane2 = random_case(seed)
        check = fold_check(check, max_coins(lane1, lane2))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
