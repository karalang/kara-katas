# LeetCode #3711: Maximum Transactions
# Without Negative Balance -- the star arm
# mirrored in Python. Regret greedy: take
# every transaction into a min-heap, and
# whenever the balance goes negative
# retract the most negative taken. The
# output is byte-identical to the Kara
# arms.

import heapq


def max_transactions(transactions):
    balance = 0
    taken = []
    count = 0
    for x in transactions:
        balance += x
        heapq.heappush(taken, x)
        count += 1
        if balance < 0:
            balance -= heapq.heappop(taken)
            count -= 1
    return count


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_case(n, span, rng):
    return [rng.next() % span - span // 2
            for _ in range(n)]


def main():
    cases = [
        [2, -5, 3, -1, -2],
        [-1, -2, -3],
        [3, -2, 3, -2, 1, -1],
        [5, -3, -4, 2],
        [],
        [0, 0, 0],
        [-5, 5],
        [5, -5],
        [1, -2, 2, -1],
        [10, -9, -9, 10],
        [3, 2, -3, 5],
        [-1, 0, -2, 0],
        [1000000000, -1000000000, 1000000000],
        [2, -1, -1, -1, 2],
    ]
    print(" ".join(str(max_transactions(c))
                   for c in cases))
    rng = Lcg(3711)
    big = 0
    for _ in range(20):
        big = fold(big, max_transactions(
            gen_case(20, 21, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3711)
    check = 0
    for _ in range(1000):
        n = 1 + rng.next() % 14
        check = fold(check, max_transactions(
            gen_case(n, 15, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
