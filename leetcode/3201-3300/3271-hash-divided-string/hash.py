# LeetCode #3271 -- Python mirror of hash.kara: over the bytes, block by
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def fold(text):
    h = 0
    for c in text:
        h = (h * 31 + ord(c)) % 1000000007
    return h


def main():
    hashes = [
        string_hash("abcd", 2),
        string_hash("mxz", 3),
        string_hash("zyxw", 1),
        string_hash("zzzz", 2),
        string_hash("thequickbrownfoxjumpsoverthelazydog", 35),
    ]
    print("[" + ", ".join(hashes) + "]")
    seed = [3271]
    long = "".join(chr(ord("a") + next_random(seed) % 26) for _ in range(1000))
    print(f"{fold(string_hash(long, 1))} {fold(string_hash(long, 10))} {string_hash(long, 100)} {string_hash(long, 1000)}")
    total = 0
    check = 0
    for _ in range(5000):
        k = 1 + next_random(seed) % 10
        blocks = 1 + next_random(seed) % 10
        s = "".join(chr(ord("a") + next_random(seed) % 26) for _ in range(k * blocks))
        h = string_hash(s, k)
        total += len(h)
        check = (check * 31 + fold(h)) % 1000000007
    print(f"5000 random strings: hash length sum {total}, checksum {check}")


main()
