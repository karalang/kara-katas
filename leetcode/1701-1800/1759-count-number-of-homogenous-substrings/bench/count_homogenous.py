# LeetCode #1759: Count Number of Homogenous Substrings -- the bench in
# Python, mirroring count_homogenous.kara: one pass keeping the length of
# the run so far.
MOD = 1000000007


def count_homogenous(s):
    count = 0
    run = 0
    prev = None
    for b in s.encode():
        run = run + 1 if b == prev else 1
        prev = b
        count = (count + run) % MOD
    return count


def main():
    seed = 1759
    strings = []
    for _ in range(1000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        n = 1 + (seed // 65536 * 32768 + seed // 65536) % 100000
        seed = (seed * 1103515245 + 12345) % 2147483648
        stay = seed // 65536 % 101
        chars = []
        last = "a"
        for i in range(n):
            seed = (seed * 1103515245 + 12345) % 2147483648
            if i == 0 or seed // 65536 % 100 >= stay:
                seed = (seed * 1103515245 + 12345) % 2147483648
                last = chr(97 + seed // 65536 % 26)
            chars.append(last)
        strings.append("".join(chars))
    check = 0
    for call in range(6000):
        s = strings[(check + call * 7919) % 1000]
        check = (check * 31 + count_homogenous(s)) % 1000000007
    print(f"6000 calls over 1000 strings: checksum {check}")


main()
