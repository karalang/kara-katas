# LeetCode #3345 -- the ★ arm in Python: counting up from n, each
# number's digits peeled off with % 10 and // 10 and multiplied, and the
# first whose product t divides is the answer.


def digit_product(x):
    product = 1
    rest = x
    while rest > 0:
        product *= rest % 10
        rest //= 10
    return product


def smallest_number(n, t):
    x = n
    while digit_product(x) % t != 0:
        x += 1
    return x


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    examples = [(10, 2), (15, 3), (24, 8), (37, 1), (100, 10), (9, 7)]
    print(show([smallest_number(n, t) for n, t in examples]))
    total = 0
    check = 0
    for n in range(1, 101):
        for t in range(1, 11):
            x = smallest_number(n, t)
            total += x
            check = (check * 31 + x) % 1000000007
    print(f"every n to 100, every t to 10: sum {total}, checksum {check}")
    print(" ".join(str(smallest_number(n, 7)) for n in range(1, 101)))


main()
