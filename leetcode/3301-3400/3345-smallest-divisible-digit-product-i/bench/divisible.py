# LeetCode #3345 -- the bench, in Python, the same as divisible.kara:
# counting up from n, each number's digits peeled off with % 10 and
# // 10 and multiplied, and the first whose product t divides is the
# answer.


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


def main():
    # every n from 1 to 1000000 with every t from 1 to 10
    total = 0
    check = 0
    for n in range(1, 1000000 + 1):
        for t in range(1, 11):
            x = smallest_number(n, t)
            total += x
            check = (check * 31 + x) % 1000000007
    print(f"every n to 1000000, every t to 10: sum {total}, checksum {check}")


main()
