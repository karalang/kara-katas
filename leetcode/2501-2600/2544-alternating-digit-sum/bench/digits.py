# LeetCode #2544: Alternating Digit Sum -- Python twin of
# bench/digits.kara: the ★ arm, the digits from the right with
# alternating signs, negated when the count is even.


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


numbers = [wide_random() % 1000000000 + 1 for _ in range(1000000)]
n = len(numbers)
check = 0
for p in range(10):
    start = check % n
    for i in range(n):
        a = alternate_digit_sum(numbers[(start + i) % n])
        check = (check * 31 + a + 100 + p) % 1000000007
print(f"10 passes over 1000000 numbers: checksum {check}")
