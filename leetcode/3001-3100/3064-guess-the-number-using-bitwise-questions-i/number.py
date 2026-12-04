# LeetCode #3064 -- Python mirror of number.kara: one question per bit,
# 2^i for i from 0 to 29; the answer is 1 exactly when n has bit i.


class Problem:
    # the judge's side: the hidden number, a count of the questions, and
    # whether any asked outside [0, 2^30 - 1]
    def __init__(self, n):
        self.n = n
        self.calls = 0
        self.out_of_range = False

    def common_set_bits(self, num):
        self.calls += 1
        if num < 0 or num > (1 << 30) - 1:
            self.out_of_range = True
        return bin(self.n & num).count("1")


def find_number(problem):
    n = 0
    for i in range(30):
        if problem.common_set_bits(1 << i) == 1:
            n = n | (1 << i)
    return n


def solve(n):
    problem = Problem(n)
    found = find_number(problem)
    return found, problem.out_of_range


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    fixed = [31, 33, 1, 1 << 29, (1 << 30) - 1, 715827882]
    line = []
    stray = False
    for n in fixed:
        found, out = solve(n)
        line.append(str(found))
        stray = stray or out
    print(" ".join(line))
    seed = 3064
    total = 0
    check = 0
    wrong = 0
    for _ in range(20000):
        ones = 1 + next_random() % 3
        n = 0
        for b in range(30):
            if next_random() % 4 < ones:
                n = n | (1 << b)
        if n == 0:
            n = 1
        found, out = solve(n)
        stray = stray or out
        if found != n:
            wrong += 1
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"20000 random numbers: sum {total}, checksum {check}, wrong {wrong}, any question out of range: {'true' if stray else 'false'}")


main()
