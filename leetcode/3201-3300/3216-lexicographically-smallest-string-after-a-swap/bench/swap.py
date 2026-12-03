# Mirror of swap.kara (the ★ arm) and its bench.


def get_smallest_string(s):
    digits = list(s)
    for i in range(len(digits) - 1):
        a = int(digits[i])
        b = int(digits[i + 1])
        if a > b and a % 2 == b % 2:
            digits[i], digits[i + 1] = digits[i + 1], digits[i]
            break
    return "".join(digits)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(n, low, width, seed):
    return "".join(str(low + next_random(seed) % width) for _ in range(n))


def main():
    seed = [3216]
    strings = []
    for _ in range(1000):
        width = 2 + next_random(seed) % 9
        low = next_random(seed) % (11 - width)
        strings.append(draw(100, low, width, seed))
    total = 0
    check = 0
    for r in range(1200):
        for t, s in enumerate(strings):
            out = get_smallest_string(s)
            d = ord(out[(t + r) % 100])
            total += d
            check = (check * 31 + d) % 1000000007
    print(f"1000 strings of 100 digits, 1200 rounds: digit sum {total}, checksum {check}")


main()
