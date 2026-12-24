#!/usr/bin/env python3
# LeetCode #3483: Unique 3-Digit Even Numbers --
# Python mirror of the star arm: a frequency table
# over digit values, borrowed from and restored as
# the hundreds (1..9), tens (0..9) and even units
# digits are chosen, so each distinct formable
# number is counted once.


def total_numbers(digits):
    freq = [0] * 10
    for d in digits:
        freq[d] += 1
    ans = 0
    for h in range(1, 10):
        if freq[h] > 0:
            freq[h] -= 1
            for t in range(10):
                if freq[t] > 0:
                    freq[t] -= 1
                    for u in range(0, 10, 2):
                        if freq[u] > 0:
                            ans += 1
                    freq[t] += 1
            freq[h] += 1
    return ans


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        total_numbers([1, 2, 3, 4]),
        total_numbers([0, 2, 2]),
        total_numbers([6, 6, 6]),
        total_numbers([1, 3, 5]),
        total_numbers([0, 0, 0]),
        total_numbers([2, 0, 2]),
        total_numbers([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]),
        total_numbers([8, 8, 8, 8]),
        total_numbers([0, 1, 2]),
        total_numbers([0, 0, 2]),
        total_numbers([2, 2, 2]),
        total_numbers([1, 1, 2]),
        total_numbers([1, 2, 2]),
        total_numbers([0, 4, 6]),
        total_numbers([9, 8, 7]),
        total_numbers([0, 2, 4, 6, 8]),
        total_numbers([1, 3, 5, 7, 9]),
        total_numbers([5, 5, 6]),
        total_numbers([0, 0, 0, 2]),
        total_numbers([3, 4, 4, 4]),
        total_numbers([0, 1, 3, 5]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big line: the sum over 2000 formula arrays
    # of length 10, digit j of array i being
    # ((i * 1103515245 + j * 1234567 + 3483) // 65536)
    # % 10, sized so the brute arm's ordered-triple
    # scan still finishes; every arm is bounded by
    # the 450 possible answers whatever the input.
    big = 0
    for i in range(2000):
        digits = []
        for j in range(10):
            digits.append(
                ((i * 1103515245 + j * 1234567 + 3483) // 65536) % 10
            )
        big += total_numbers(digits)
    print(f"big case: {big}")
    # 2000 random cases from the LCG, within the
    # constraints: length 3..10, each digit 0..9,
    # drawn in that order.
    seed = 3483
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        length = 3 + r % 8
        digits = []
        for _i in range(length):
            seed, r = next_random(seed)
            digits.append(r % 10)
        check = fold_check(check, total_numbers(digits))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
