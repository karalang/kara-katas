# LeetCode #3704: Count No-Zero Pairs That
# Sum to N -- the star arm mirrored in
# Python. Count ordered pairs (a, b) of
# positive integers with a + b = n and
# neither containing the digit 0. Digit DP
# least-significant first over carry by
# alive_a by alive_b: an alive summand may
# put 1..9 and stay alive or (except at
# position 0) 0 and terminate, forcing
# higher digits to 0; a dead summand puts
# only 0. Choosing da forces db through the
# column sum. The output is byte-identical
# to the Kara arms.


def count_no_zero_pairs(n):
    if n < 2:
        return 0
    digits = []
    t = n
    while t > 0:
        digits.append(t % 10)
        t //= 10
    # State index carry * 4 + alive_a * 2
    # + alive_b; both start alive, carry 0.
    dp = [0] * 8
    dp[3] = 1
    for pos, d in enumerate(digits):
        nxt = [0] * 8
        for carry in range(2):
            for alive_a in range(2):
                for alive_b in range(2):
                    val = dp[carry * 4
                             + alive_a * 2
                             + alive_b]
                    if val == 0:
                        continue
                    da_lo = 1 if (alive_a
                                  and pos == 0) \
                        else 0
                    da_hi = 10 if alive_a else 1
                    for da in range(da_lo, da_hi):
                        next_a = 1 if da > 0 else 0
                        for carry_out in range(2):
                            db = (d + 10 * carry_out
                                  - carry - da)
                            if db < 0 or db > 9:
                                continue
                            if not alive_b and db != 0:
                                continue
                            if (alive_b and pos == 0
                                    and db == 0):
                                continue
                            next_b = 1 if db > 0 \
                                else 0
                            nxt[carry_out * 4
                                + next_a * 2
                                + next_b] += val
        dp = nxt
    return dp[0] + dp[1] + dp[2] + dp[3]


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    cases = [
        2,
        3,
        11,
        4,
        5,
        9,
        10,
        19,
        20,
        99,
        100,
        101,
        110,
        111,
        199,
        999,
        1000,
        1001,
        12345,
        99999,
        100000,
        111111,
        1,
        0,
        -5,
    ]
    print(" ".join(
        str(count_no_zero_pairs(n))
        for n in cases))
    rng = Lcg(3704)
    big = 0
    for _ in range(20):
        n = 1 + rng.next() % 200000
        big = fold(big, count_no_zero_pairs(n))
    print(f"big case: checksum {big}")
    rng = Lcg(3704)
    check = 0
    for _ in range(1000):
        n = 2 + rng.next() % 499
        check = fold(check,
                     count_no_zero_pairs(n))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
