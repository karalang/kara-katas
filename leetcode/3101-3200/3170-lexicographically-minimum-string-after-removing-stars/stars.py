# Mirror of stars.kara (the ★ arm): one stack of positions per letter,
# each star popping the newest position of the smallest letter.


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def draw(n, letters, stars, seed):
    s = []
    open_ = 0
    for _ in range(n):
        if open_ > 0 and next_random(seed) % 100 < stars:
            s.append('*')
            open_ -= 1
        else:
            s.append(chr(ord('a') + next_random(seed) % letters))
            open_ += 1
    return "".join(s)


def clear_stars(s):
    stacks = [[] for _ in range(26)]
    gone = [False] * len(s)
    for i, c in enumerate(s):
        if c == '*':
            gone[i] = True
            for letter in range(26):
                if stacks[letter]:
                    gone[stacks[letter].pop()] = True
                    break
        else:
            stacks[ord(c) - 97].append(i)
    return "".join(c for i, c in enumerate(s) if not gone[i])


def fold(text, check):
    c = check
    for b in text.encode():
        c = (c * 31 + b) % 1000000007
    return c


def main():
    examples = ["aaba*", "abc", "aaaa**", "abab*", "zyx**"]
    print(" ".join(clear_stars(s) for s in examples))
    seed = [3170]
    line = []
    for letters, stars in [(26, 30), (2, 45), (26, 0)]:
        left = clear_stars(draw(100000, letters, stars, seed))
        line.append(f"{len(left)} ({fold(left, 0)})")
    print(" ".join(line))
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 20
        letters = 1 + next_random(seed) % 4
        stars = next_random(seed) % 60
        left = clear_stars(draw(n, letters, stars, seed))
        total += len(left)
        check = fold(left, check)
    print(f"3000 random strings: {total} characters, checksum {check}")


main()
