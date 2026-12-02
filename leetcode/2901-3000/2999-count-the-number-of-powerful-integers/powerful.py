# LeetCode #2999: Count the Number of Powerful Integers -- the mirror of
# powerful.kara: the count up to n, walking n's prefix digit by digit,
# taken at finish and at start - 1.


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


SEED = [0]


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
    print(f"{number_of_powerful_int(1, 6000, 4, '124')} {number_of_powerful_int(15, 215, 6, '10')} {number_of_powerful_int(1000, 2000, 4, '3000')}")
    top = 1000000000000000
    print(f"{number_of_powerful_int(1, top, 9, '1')} {number_of_powerful_int(1, top, 1, '1')} {number_of_powerful_int(1, top, 4, '4444')}")
    SEED[0] = 2999
    total = 0
    check = 0
    for _ in range(20000):
        finish = some_number(15)
        start = 1 + some_number(15) % finish
        limit = 1 + next_random() % 9
        most = len(str(finish))
        length = 1 + next_random() % most
        s = str(1 + next_random() % limit)
        for _ in range(1, length):
            s = s + str(next_random() % (limit + 1))
        count = number_of_powerful_int(start, finish, limit, s)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random cases: count {total}, checksum {check}")


main()
