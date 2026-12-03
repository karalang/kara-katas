# Mirror of encrypted.kara (the ★ arm) and its bench.


def get_encrypted_string(s, k):
    chars = list(s)
    n = len(chars)
    return "".join(chars[(i + k) % n] for i in range(n))


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3210]
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    strings = []
    ks = []
    for _ in range(1000):
        strings.append("".join(alphabet[next_random(seed) % 26] for _ in range(100)))
        ks.append(1 + next_random(seed) % 10000)
    total = 0
    check = 0
    for _ in range(500):
        for t, s in enumerate(strings):
            out = get_encrypted_string(s, ks[t])
            d = ord(out[t % 100])
            total += d
            check = (check * 31 + d) % 1000000007
    print(f"1000 strings of 100 letters, 500 rounds: letter sum {total}, checksum {check}")


main()
