# LeetCode #1888: Minimum Number of Flips to Make the Binary String Alternating --
# the ★ arm in Python


def min_flips(s):
    n = len(s)
    best = n
    diff = 0
    for i in range(2 * n):
        if int(s[i % n]) != i % 2:
            diff += 1
        if i >= n:
            if int(s[(i - n) % n]) != (i - n) % 2:
                diff -= 1
        if i >= n - 1:
            best = min(best, diff, n - diff)
    return best


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_bits(n):
    return "".join("0" if next_random() % 2 == 0 else "1" for _ in range(n))


def main():
    global seed
    print(f"{min_flips('111000')} {min_flips('010')} {min_flips('1110')}")
    print(" ".join(str(min_flips(s)) for s in ["0", "1", "00", "01", "001", "0011", "11111", "1001"]))
    seed = 1888
    a = random_bits(100000)
    b = random_bits(99999)
    seam = "".join("0" if (i + (1 if i >= 50000 else 0)) % 2 == 0 else "1" for i in range(99999))
    print(f"the most: {min_flips(a)} {min_flips('0' * 100000)} {min_flips(b)} {min_flips(seam)}")
    none = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        k = min_flips(random_bits(n))
        if k == 0:
            none += 1
        check = (check * 31 + k) % 1000000007
    print(f"3000 random cases: {none} needing no flip, checksum {check}")


if __name__ == "__main__":
    main()
