# LeetCode #3343 -- the ★ arm in Python: the digits counted, then a table
# over them from 0 to 9 of the ways to fill e even positions with digits
# summing to s, each digit's copies split between the even and odd
# positions still free by two binomials from Pascal's triangle.
MOD = 1000000007


def count_balanced_permutations(num):
    n = len(num)
    count = [0] * 10
    total = 0
    for ch in num:
        d = ord(ch) - ord("0")
        count[d] += 1
        total += d
    if total % 2 == 1:
        return 0
    half = total // 2
    evens = (n + 1) // 2
    odds = n // 2
    choose = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        choose[i][0] = 1
        for j in range(1, i + 1):
            choose[i][j] = (choose[i - 1][j - 1] + choose[i - 1][j]) % MOD
    ways = [[0] * (half + 1) for _ in range(evens + 1)]
    ways[0][0] = 1
    placed = 0
    for d in range(10):
        c = count[d]
        nxt = [[0] * (half + 1) for _ in range(evens + 1)]
        for e in range(evens + 1):
            o = placed - e
            if o < 0 or o > odds:
                continue
            for s in range(half + 1):
                if ways[e][s] == 0:
                    continue
                for k in range(c + 1):
                    ne, no, ns = e + k, o + c - k, s + d * k
                    if ne > evens or no > odds or ns > half:
                        continue
                    spread = choose[evens - e][k] * choose[odds - o][c - k] % MOD
                    nxt[ne][ns] = (nxt[ne][ns] + ways[e][s] * spread) % MOD
        ways = nxt
        placed += c
    return ways[evens][half]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_digits(seed, length, kinds):
    return "".join(str(next_random(seed) % kinds) for _ in range(length))


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    examples = ["123", "112", "12345", "00", "11112", "1199"]
    print(show([count_balanced_permutations(x) for x in examples]))
    seed = [3343]
    long = ["9" * 80, "0123456789" * 8]
    for _ in range(3):
        num = random_digits(seed, 79, 10)
        total = sum(ord(ch) - ord("0") for ch in num)
        last = 2 * (next_random(seed) % 5) + total % 2
        long.append(num + str(last))
    print(show([count_balanced_permutations(x) for x in long]))
    total = 0
    check = 0
    for _ in range(2000):
        length = 2 + next_random(seed) % 29
        kinds = 1 + next_random(seed) % 10
        ways = count_balanced_permutations(random_digits(seed, length, kinds))
        total += ways
        check = (check * 31 + ways) % 1000000007
    print(f"2000 random strings: sum {total}, checksum {check}")


main()
