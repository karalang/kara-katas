# LeetCode #3210 -- the index arm in Python, mirrored line for line.


def get_encrypted_string(s, k):
    chars = list(s)
    n = len(chars)
    return "".join(chars[(i + k) % n] for i in range(n))


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(n, letters, seed):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    return "".join(alphabet[next_random(seed) % letters] for _ in range(n))


def digest(s):
    a = 7
    for c in s.encode():
        a = (a * 131 + c) % 1000000007
    return a


def main():
    cases = [("dart", 3), ("aaa", 1), ("z", 10000), ("abc", 9), ("leetcode", 10000)]
    answers = [get_encrypted_string(s, k) for s, k in cases]
    print("[" + ", ".join(answers) + "]")
    seed = [3210]
    long = draw(100, 26, seed)
    turned = [get_encrypted_string(long, k) for k in [1, 99, 100, 10000]]
    print(turned[0])
    print(f"{turned[1]} {str(turned[2] == long).lower()} {str(turned[3] == long).lower()}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 100
        letters = 2 + next_random(seed) % 25
        s = draw(n, letters, seed)
        k = 1 + next_random(seed) % 10000
        d = digest(get_encrypted_string(s, k))
        total += d % 1000
        check = (check * 31 + d) % 1000000007
    print(f"3000 random strings: digest sum {total}, checksum {check}")


main()
