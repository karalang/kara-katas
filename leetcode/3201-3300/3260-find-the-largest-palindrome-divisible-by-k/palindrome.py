# LeetCode #3260 -- Python mirror of the starred arm: a greedy over the
# digit pairs, outermost first, with a table of the remainders the pairs
# further in can still make.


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


seed = 3260


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(s):
    h = 0
    for c in s:
        h = (h * 131 + int(c) + 1) % 1000000007
    return h


def main():
    print(f"{largest_palindrome(3, 5)} {largest_palindrome(1, 4)} {largest_palindrome(5, 6)}")
    for n in range(1, 9):
        print(" ".join(largest_palindrome(n, k) for k in range(1, 10)))
    for n in [100000, 99999]:
        hashes = [fold(largest_palindrome(n, k)) for k in range(1, 10)]
        print(f"{n}: [" + ", ".join(str(h) for h in hashes) + "]")
    check = 0
    nines = 0
    for _ in range(3000):
        n = 1 + next_random() % 60
        k = 1 + next_random() % 9
        s = largest_palindrome(n, k)
        nines += s.count("9")
        check = (check * 31 + fold(s)) % 1000000007
    print(f"3000 random lengths: {nines} nines, checksum {check}")


main()
