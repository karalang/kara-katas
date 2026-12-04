# LeetCode #3340 -- the ★ arm in Python: one pass over the digits, each
# added at an even index and taken off at an odd one; balanced when the
# two sums cancel.


def is_balanced(num):
    difference = 0
    for i, b in enumerate(num.encode()):
        digit = b - 48
        if i % 2 == 0:
            difference += digit
        else:
            difference -= digit
    return difference == 0


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_digits(seed, n, top):
    return "".join("0123456789"[next_random(seed) % top] for _ in range(n))


def show(values):
    return "[" + ", ".join("true" if v else "false" for v in values) + "]"


def main():
    examples = ["1234", "24123", "77", "70", "0000"]
    print(show([is_balanced(num) for num in examples]))
    tail = "9" + "0" * 98 + "9"
    big = ["90" * 50, "45" * 50, tail]
    print(show([is_balanced(num) for num in big]))
    seed = [3340]
    balanced = 0
    check = 0
    for rnd in range(4000):
        n = 2 + next_random(seed) % 11 if rnd < 2000 else 100
        top = 1 + next_random(seed) % 10
        num = random_digits(seed, n - 1, top)
        difference = 0
        for i, b in enumerate(num.encode()):
            difference += (b - 48) if i % 2 == 0 else -(b - 48)
        wanted = difference if n % 2 == 0 else -difference
        last = wanted if 0 <= wanted <= 9 and next_random(seed) % 2 == 0 else next_random(seed) % 10
        num += str(last)
        answer = is_balanced(num)
        if answer:
            balanced += 1
        check = (check * 31 + (1 if answer else 2)) % 1000000007
    print(f"4000 random strings: {balanced} balanced, checksum {check}")


main()
