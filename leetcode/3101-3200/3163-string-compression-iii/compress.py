# Mirror of compress.kara (the ★ arm): take the run at i, at most 9 long,
# and write its length and its letter.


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


def draw(n, letters, stay, seed):
    word = []
    c = 0
    for _ in range(n):
        if next_random(seed) % 100 >= stay:
            c = next_random(seed) % letters
        word.append(chr(ord('a') + c))
    return "".join(word)


def fold(text, check):
    c = check
    for b in text.encode():
        c = (c * 31 + b) % 1000000007
    return c


def main():
    examples = ["abcde", "aaaaaaaaaaaaaabb", "z", "ccccccccc", "ddddddddddddddddddd"]
    print(" ".join(compressed_string(w) for w in examples))
    seed = [3163]
    line = []
    for letters, stay in [(1, 0), (3, 95), (26, 10)]:
        comp = compressed_string(draw(200000, letters, stay, seed))
        line.append(f"{len(comp)} ({fold(comp, 0)})")
    print(" ".join(line))
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 30
        letters = 1 + next_random(seed) % 4
        comp = compressed_string(draw(n, letters, 60, seed))
        total += len(comp)
        check = fold(comp, check)
    print(f"3000 random words: {total} characters, checksum {check}")


main()
