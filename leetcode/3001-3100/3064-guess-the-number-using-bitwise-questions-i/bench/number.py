# LeetCode #3064 -- the bench, in Python, the same as number.kara: one
# question per bit, 2^i for i from 0 to 29; the answer is 1 exactly when
# n has bit i.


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
    # 700000 hidden numbers from 1 to 2^30 - 1, all drawn before any is
    # found, each with a judge of its own
    global seed
    seed = 3064
    numbers = []
    for _ in range(700000):
        high = next_random()
        low = next_random()
        numbers.append(1 + (high * 32768 + low) % 1073741823)
    total = 0
    check = 0
    asked = 0
    for n in numbers:
        problem = Problem(n)
        found = find_number(problem)
        asked += problem.calls
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"700000 numbers, {asked} questions: sum {total}, checksum {check}")


main()
