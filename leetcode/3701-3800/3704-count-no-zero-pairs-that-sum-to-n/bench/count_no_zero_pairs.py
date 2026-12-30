# Bench for LeetCode #3704: the star arm on
# 200000 cases generated in the loop. The LCG
# seeded 3704 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case is n =
# 1000000000000000 - draw, just below the 10^15
# ceiling (draw is at most 32767). Each case
# runs the iterative digit DP over carry by
# alive_a by alive_b, least-significant digit
# first: an alive summand may put 1..9 and stay
# alive or (except at position 0) 0 and
# terminate, a dead summand puts only 0, and
# choosing da forces db through the column sum;
# generation is inside the timed region for
# every implementation. The sink folds each
# answer with fold(check, ans), where
# fold(check, v) = (check * 131 + v) %
# 1000000007 -- ans is below 10^15, so the fold
# is exact in i64 -- and prints "200000 cases:
# checksum N".
#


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
    rng = Lcg(3704)
    check = 0
    for _ in range(200000):
        n = 1000000000000000 - rng.next()
        check = fold(check,
                     count_no_zero_pairs(n))
    print(f"200000 cases: checksum {check}")


if __name__ == "__main__":
    main()
