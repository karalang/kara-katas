# LeetCode #3216 -- the first-descent arm in Python, mirrored line for line.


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


def digest(s):
    a = 7
    for c in s.encode():
        a = (a * 131 + c) % 1000000007
    return a


def main():
    cases = ["45320", "001", "20", "97", "13579", "21"]
    answers = [get_smallest_string(s) for s in cases]
    print("[" + ", ".join(answers) + "]")
    seed = [3216]
    drawn = draw(100, 0, 10, seed)
    late = "0" * 98 + "86"
    print(get_smallest_string(drawn))
    print(get_smallest_string(late))
    total = 0
    check = 0
    for _ in range(3000):
        n = 2 + next_random(seed) % 99
        width = 2 + next_random(seed) % 9
        low = next_random(seed) % (11 - width)
        s = draw(n, low, width, seed)
        d = digest(get_smallest_string(s))
        total += d % 1000
        check = (check * 31 + d) % 1000000007
    print(f"3000 random strings: digest sum {total}, checksum {check}")


main()
