# Mirror of better.kara (the ★ arm): each piece's count added to its
# letter's tally in one pass, the tallies written out in order.


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def better_compression(compressed):
    tally = [0] * 26
    letter = 0
    count = 0
    for b in compressed.encode():
        if ord('a') <= b <= ord('z'):
            tally[letter] += count
            letter = b - ord('a')
            count = 0
        else:
            count = count * 10 + (b - ord('0'))
    tally[letter] += count
    better = []
    for i in range(26):
        if tally[i] > 0:
            better.append(chr(ord('a') + i))
            better.append(str(tally[i]))
    return "".join(better)


def draw(length, letters, most, seed):
    text = []
    size = 0
    while True:
        letter = chr(ord('a') + next_random(seed) % letters)
        count = 1 + next_random(seed) % most
        piece = f"{letter}{count}"
        if size + len(piece) > length:
            break
        text.append(piece)
        size += len(piece)
    if not text:
        text.append("a1")
    return "".join(text)


def fold(text, check):
    c = check
    for b in text.encode():
        c = (c * 31 + b) % 1000000007
    return c


def main():
    backwards = "".join(f"{chr(ord('a') + i)}1" for i in reversed(range(26)))
    examples = ["a3c9b2c1", "c2b3a1", "a2b4c1", "z10000", backwards]
    print(" ".join(better_compression(t) for t in examples))
    seed = [3167]
    line = []
    for letters, most in [(26, 10000), (3, 9), (1, 99)]:
        better = better_compression(draw(60000, letters, most, seed))
        line.append(f"{better} ({fold(better, 0)})")
    print(" ".join(line))
    total = 0
    check = 0
    for _ in range(3000):
        length = 2 + next_random(seed) % 29
        letters = 1 + next_random(seed) % 6
        better = better_compression(draw(length, letters, 30, seed))
        total += len(better)
        check = fold(better, check)
    print(f"3000 random texts: {total} characters, checksum {check}")


main()
