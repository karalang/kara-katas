# Mirror of compress.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def compressed_string(word):
    letters = word.encode()
    n = len(letters)
    comp = []
    i = 0
    while i < n:
        c = letters[i]
        run = 1
        while run < 9 and i + run < n and letters[i + run] == c:
            run += 1
        comp.append(chr(ord('0') + run))
        comp.append(chr(c))
        i += run
    return "".join(comp)


def main():
    seed = [3163]
    words = []
    for w in range(24):
        letters = 1 + (w * 5) % 26
        stay = (w * 37) % 96
        word = []
        c = 0
        for _ in range(200000):
            if next_random(seed) % 100 >= stay:
                c = next_random(seed) % letters
            word.append(chr(ord('a') + c))
        words.append("".join(word))
    total = 0
    check = 0
    for _ in range(3):
        for word in words:
            comp = compressed_string(word).encode()
            n = len(comp)
            total += n
            check = (check * 31 + n + comp[0] + comp[n // 2] + comp[n - 1]) % 1000000007
    print(f"24 words of 200000 letters, 3 rounds: {total} characters, checksum {check}")


main()
