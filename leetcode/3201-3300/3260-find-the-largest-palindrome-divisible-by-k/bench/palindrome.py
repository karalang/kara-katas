# LeetCode #3260 -- a greedy over the digit pairs, outermost first, with
# a table of the remainders the pairs further in can still make. The
# bench, in Python.


def largest_palindrome(n, k):
    pairs = (n + 1) // 2
    power = [1 % k] * n
    for i in range(1, n):
        power[i] = power[i - 1] * 10 % k
    weight = [power[i] if i == n - 1 - i else (power[i] + power[n - 1 - i]) % k for i in range(pairs)]
    reach = [[False] * k for _ in range(pairs + 1)]
    reach[pairs][0] = True
    for i in range(pairs - 1, -1, -1):
        for r in range(k):
            if reach[i + 1][r]:
                for d in range(10):
                    reach[i][(r + d * weight[i]) % k] = True
    digits = [0] * n
    need = 0
    for i in range(pairs):
        d = 9
        while not reach[i + 1][(need - d * weight[i]) % k]:
            d -= 1
        digits[i] = d
        digits[n - 1 - i] = d
        need = (need - d * weight[i]) % k
    return "".join(str(d) for d in digits)


def fold(s):
    # a hash of a long answer: its digits folded left to right
    h = 0
    for c in s:
        h = (h * 131 + int(c) + 1) % 1000000007
    return h


def main():
    # every k from 1 to 9 at 100000 digits, the constraints' most, and
    # the three lengths below it
    check = 0
    nines = 0
    for n in [100000, 99999, 99998, 99997]:
        for k in range(1, 10):
            s = largest_palindrome(n, k)
            nines += s.count("9")
            check = (check * 31 + fold(s)) % 1000000007
    print(f"9 divisors at 4 lengths: {nines} nines, checksum {check}")


main()
