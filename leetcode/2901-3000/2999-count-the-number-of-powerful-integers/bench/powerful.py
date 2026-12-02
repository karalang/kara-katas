# LeetCode #2999: Count the Number of Powerful Integers -- the bench:
# 500000 random cases, finish of 1 to 15 digits as LeetCode allows,
# answered 10 times by ★.


def up_to(n, limit, s):
    t = str(n)
    if len(t) < len(s):
        return 0
    free = len(t) - len(s)
    count = 0
    for i in range(free):
        d = ord(t[i]) - 48
        rest = free - i - 1
        if d > limit:
            return count + (limit + 1) ** (rest + 1)
        count += d * (limit + 1) ** rest
    if t[free:] >= s:
        count += 1
    return count


def number_of_powerful_int(start, finish, limit, s):
    return up_to(finish, limit, s) - up_to(start - 1, limit, s)


SEED = [2999]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def some_number(most):
    length = 1 + next_random() % most
    x = 1 + next_random() % 9
    for _ in range(1, length):
        x = x * 10 + next_random() % 10
    return x


def main():
    count, rounds = 500000, 10
    cases = []
    for _ in range(count):
        finish = some_number(15)
        start = 1 + some_number(15) % finish
        limit = 1 + next_random() % 9
        length = 1 + next_random() % len(str(finish))
        s = str(1 + next_random() % limit)
        for _ in range(1, length):
            s = s + str(next_random() % (limit + 1))
        cases.append((start, finish, limit, s))
    check = 0
    for rnd in range(rounds):
        for start, finish, limit, s in cases:
            check = (check * 31 + number_of_powerful_int(start, finish, limit, s) % 1000000007 + rnd) % 1000000007
    print(f"{count} cases, {rounds} rounds: checksum {check}")


main()
