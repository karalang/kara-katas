# LeetCode #3728: Stable Subarrays
# With Equal Boundary and Interior
# Sum -- the star arm mirrored in
# Python. Prefix sums plus a dict of
# left endpoints keyed by (value,
# value + pref[l + 1]), inserted with
# a two-step delay so length at
# least 3 is enforced. The output is
# byte-identical to the Kara arms.


def count_stable_subarrays(capacity):
    pref = [0]
    for x in capacity:
        pref.append(pref[-1] + x)
    counts = {}
    ans = 0
    for r in range(len(capacity)):
        if r >= 2:
            l = r - 2
            key = (capacity[l],
                   capacity[l] + pref[l + 1])
            counts[key] = counts.get(key, 0) + 1
        ans += counts.get(
            (capacity[r], pref[r]), 0)
    return ans


def fold(check, val):
    return ((check * 131 + val) % 1000000007
            + 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_capacity(length, bound, rng):
    return [rng.next() % bound - bound // 2
            for _ in range(length)]


def main():
    cases = [[9, 3, 3, 3, 9], [1, 2, 3, 4, 5], [-4, 4, 0, 0, -8, -4], [0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0, 0], [1, 1, 1, 1], [5, 5, 5], [2, 2, 2], [3, 1, 2, 3], [0, 1, -1, 0], [-1, 0, -1], [2, 0, 2, 0, 2], [1, 0, 1, 0, 1], [4, 4, 0, 4], [0, 0], [7], [], [1000000000, 500000000, 500000000, 1000000000], [-1000000000, -500000000, -500000000, -1000000000]]
    print(" ".join(
        str(count_stable_subarrays(c))
        for c in cases))
    rng = Lcg(3728)
    big = 0
    for _ in range(200):
        capacity = gen_capacity(60, 5, rng)
        big = fold(big,
                   count_stable_subarrays(capacity))
    print(f"big case: checksum {big}")
    rng = Lcg(3728)
    check = 0
    for _ in range(1000):
        length = 3 + rng.next() % 12
        capacity = gen_capacity(length, 7, rng)
        check = fold(
            check,
            count_stable_subarrays(capacity))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
