# LeetCode #3271 -- the bench, in Python, the same as hash.kara: over the bytes, block by
# block, each block's letters summed by their place in the alphabet, the
# sum taken mod 26, and that place's letter appended.


def string_hash(s, k):
    data = s.encode()
    result = []
    start = 0
    while start < len(data):
        total = 0
        for i in range(start, start + k):
            total += data[i] - ord("a")
        result.append(chr(ord("a") + total % 26))
        start += k
    return "".join(result)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def fold(text):
    h = 0
    for c in text:
        h = (h * 31 + ord(c)) % 1000000007
    return h


def main():
    # 200 random strings of 1000 letters, the constraints' most, each
    # hashed with every block length that divides 1000, 16 rounds, all
    # drawn before any is answered
    seed = [3271]
    strings = []
    for _ in range(200):
        strings.append("".join(chr(ord("a") + next_random(seed) % 26) for _ in range(1000)))
    divisors = [k for k in range(1, 1001) if 1000 % k == 0]
    total = 0
    check = 0
    for _ in range(16):
        for s in strings:
            for k in divisors:
                h = string_hash(s, k)
                total += len(h)
                check = (check * 31 + fold(h)) % 1000000007
    print(f"200 strings of 1000 letters, 16 block lengths, 16 rounds: hash length sum {total}, checksum {check}")


main()
