# LeetCode #3668: Restore Finishing
# Order -- the star arm mirrored in
# Python. order lists the IDs 1..n in
# finishing order and friends lists the
# friends' IDs in strictly increasing
# order; return the friends' IDs in
# finishing order, by collecting
# friends into a set and filtering
# order down to its members. The
# output is byte-identical to the Kara
# arms.
#


def recover_order(order, friends):
    friend_set = set(friends)
    return [x for x in order
            if x in friend_set]


def fold(check, x):
    return (check * 131 + x) % 1000000007


def fold_all(check, out):
    for x in out:
        check = fold(check, x)
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def shuffled(n, a, b, t):
    v = list(range(1, n + 1))
    for i in range(n - 1, 0, -1):
        j = (a * t + b * i) % (i + 1)
        v[i], v[j] = v[j], v[i]
    return v


def big_case(t):
    n = 1 + t % 100
    order = shuffled(n, 37, 53, t)
    m = min(1 + t % 8, n)
    friends = sorted(shuffled(n, 91, 29, t)[:m])
    return order, friends


def shuffle_random(rng, n):
    v = list(range(1, n + 1))
    for i in range(n - 1, 0, -1):
        j = rng.next() % (i + 1)
        v[i], v[j] = v[j], v[i]
    return v


def random_case(rng):
    n = 1 + rng.next() % 20
    order = shuffle_random(rng, n)
    m = 1 + rng.next() % min(8, n)
    friends = sorted(shuffle_random(rng, n)[:m])
    return order, friends


def format_case(out):
    if not out:
        return "[]"
    return " ".join(str(x) for x in out)


def main():
    cases = [
        ([3, 1, 2, 5, 4], [1, 3, 4]),
        ([1, 4, 5, 3, 2], [2, 5]),
        ([1], [1]),
        ([2, 1], [1]),
        ([2, 1], [2]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([5, 4, 3, 2, 1], [2, 4]),
        ([2, 4, 6, 1, 3, 5], [1, 3, 5]),
        ([2, 4, 6, 1, 3, 5], [2, 4, 6]),
        ([3, 1, 2], []),
        ([], []),
        ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
         [1, 3, 5, 7, 9]),
        ([8, 1, 7, 2, 6, 3, 5, 4],
         [1, 2, 3, 4, 5, 6, 7, 8]),
        ([6, 5, 4, 3, 2, 1], [6]),
        ([6, 5, 4, 3, 2, 1], [1]),
        ([3, 1, 4, 2], [2, 4]),
        ([1, 3, 5, 2, 4, 6], [4, 5, 6]),
    ]
    print(" | ".join(
        format_case(recover_order(order,
                                  friends))
        for order, friends in cases))
    big = 0
    for t in range(200):
        order, friends = big_case(t)
        big = fold_all(
            big, recover_order(order, friends))
    print(f"big case: checksum {big}")
    rng = Lcg(3668)
    check = 0
    for _ in range(1000):
        order, friends = random_case(rng)
        check = fold_all(
            check,
            recover_order(order, friends))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
