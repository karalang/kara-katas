# Mirror of better.kara's bench (the ★ arm).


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


def main():
    seed = [3167]
    texts = []
    for t in range(40):
        letters = 1 + (t * 7) % 26
        text = []
        size = 0
        while True:
            letter = chr(ord('a') + next_random(seed) % letters)
            count = 1 + next_random(seed) % 10000
            piece = f"{letter}{count}"
            if size + len(piece) > 60000:
                break
            text.append(piece)
            size += len(piece)
        texts.append("".join(text))
    total = 0
    check = 0
    for _ in range(20):
        for text in texts:
            better = better_compression(text)
            total += len(better)
            for b in better.encode():
                check = (check * 31 + b) % 1000000007
    print(f"40 texts of 60000 characters, 20 rounds: {total} characters, checksum {check}")


main()
