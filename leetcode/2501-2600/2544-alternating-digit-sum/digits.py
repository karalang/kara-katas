# LeetCode #2544: Alternating Digit Sum -- Python mirror of the ★ arm
# (digits.kara): the digits from the right, each sign the opposite of
# the one before, and the whole negated when the count is even.


def alternate_digit_sum(n):
    total = 0
    sign = 1
    count = 0
    while n > 0:
        total += sign * (n % 10)
        sign = -sign
        count += 1
        n //= 10
    return total if count % 2 == 1 else -total


seed = 2544


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    x = next_random()
    return x * 32768 + next_random()


fixed = [521, 111, 886996, 1, 10, 1000000000, 909090909, 123456789, 99]
for n in fixed:
    print(f"{n} -> {alternate_digit_sum(n)}")
for count, top in [(2000, 1000), (2000, 1000000000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = wide_random() % top + 1
        a = alternate_digit_sum(n)
        total += a
        check = (check * 31 + a + 100) % 1000000007
    print(f"{count} numbers to {top}: total {total}, checksum {check}")
