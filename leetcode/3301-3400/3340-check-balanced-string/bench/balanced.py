# LeetCode #3340 -- the bench, in Python, the same as balanced.kara: one pass over the digits, each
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


def main():
    # 800000 strings of 100 digits, the constraints' most, all cut before
    # any is answered from a run of 4000100 random digits, each string
    # starting 5 digits after the last
    seed = [3340]
    pool = random_digits(seed, 4000100, 10)
    strings = [pool[5 * i:5 * i + 100] for i in range(800000)]
    balanced = 0
    check = 0
    for num in strings:
        answer = is_balanced(num)
        if answer:
            balanced += 1
        check = (check * 31 + (1 if answer else 2)) % 1000000007
    print(f"{len(strings)} strings of 100 digits: {balanced} balanced, checksum {check}")


main()
