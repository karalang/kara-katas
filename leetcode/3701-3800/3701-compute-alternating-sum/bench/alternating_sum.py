# Bench for LeetCode #3701: the star arm on
# 5000 cases generated in the loop. The LCG
# seeded 3701 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases, and each case is
# 1000 values, each draw % 100 + 1, so uniform
# in 1..100; generation is inside the timed
# region for every implementation. Each case
# runs the star arm: enumerate pairs each
# value with its index, map signs it by the
# index's parity, and sum folds the signed
# values. The sink folds each answer with
# fold(check, ans + 100000), where fold(check,
# v) = (check * 131 + v) % 1000000007 -- the
# shift keeps every folded value positive,
# since no answer here is below -50000 -- and
# prints "5000 cases: checksum N".
#


def alternating_sum(nums):
    return sum(x if i % 2 == 0 else -x
               for i, x in enumerate(nums))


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
    rng = Lcg(3701)
    check = 0
    for _ in range(5000):
        nums = [rng.next() % 100 + 1
                for _ in range(1000)]
        check = fold(check,
                     alternating_sum(nums) + 100000)
    print(f"5000 cases: checksum {check}")


if __name__ == "__main__":
    main()
