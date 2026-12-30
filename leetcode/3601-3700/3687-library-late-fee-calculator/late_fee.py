# LeetCode #3687: Library Late Fee Calculator -- the
# star arm mirrored in Python. Premium problem; the
# statement follows a secondary source. Each book in
# daysLate costs 1 if 1 day late, 2 per day if 2 to
# 5 days late, and 3 per day if more than 5 days
# late (0 for a non-positive entry, the arms'
# convention); return the total. The output is byte-
# identical to the Kara arms.
#

def late_fee(days_late):
    return sum(
        1 if d == 1
        else 2 * d if 2 <= d <= 5
        else 3 * d if d > 5
        else 0
        for d in days_late)


def fold(check, x):
    return (check * 131 + x) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    n = 1 + t % 100
    return [1 + (37 * t + 53 * i) % 30
            for i in range(n)]


def random_case(rng):
    n = 1 + rng.next() % 20
    return [1 + rng.next() % 12
            for _ in range(n)]


def main():
    cases = [
        [1, 3, 6],
        [4, 1, 7, 2],
        [],
        [1],
        [2],
        [5],
        [6],
        [0],
        [-3],
        [1, 1, 1],
        [2, 3, 4, 5],
        [6, 7, 8],
        [1, 2, 3, 4, 5, 6],
        [10],
        [0, 1, 0, 6],
        [5, 6],
        [100],
        [3, 3, 3],
    ]
    print(" | ".join(
        str(late_fee(days)) for days in cases))
    big = 0
    for t in range(200):
        big = fold(big, late_fee(big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3687)
    check = 0
    for _ in range(1000):
        check = fold(
            check, late_fee(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
