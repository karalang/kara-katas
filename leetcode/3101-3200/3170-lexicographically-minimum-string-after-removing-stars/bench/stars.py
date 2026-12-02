# Mirror of stars.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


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


def main():
    seed = [3170]
    strings = []
    for t in range(24):
        letters = 1 + (t * 5) % 26
        stars = 2 * t
        s = []
        open_ = 0
        for _ in range(100000):
            if open_ > 0 and next_random(seed) % 100 < stars:
                s.append('*')
                open_ -= 1
            else:
                s.append(chr(ord('a') + next_random(seed) % letters))
                open_ += 1
        strings.append("".join(s))
    total = 0
    check = 0
    for _ in range(8):
        for s in strings:
            left = clear_stars(s)
            total += len(left)
            for b in left.encode():
                check = (check * 31 + b) % 1000000007
    print(f"24 strings of 100000 characters, 8 rounds: {total} characters left, checksum {check}")


main()
