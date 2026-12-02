# LeetCode #1927: Sum Game -- bench: the ★ arm over 20 strings of 10^5
# characters built once, 1000 calls


def sum_game(num):
    half = len(num) // 2
    s = [0, 0]
    marks = [0, 0]
    for i, ch in enumerate(num):
        side = 0 if i < half else 1
        if ch == '?':
            marks[side] += 1
        else:
            s[side] += ord(ch) - ord('0')
    return (marks[0] + marks[1]) % 2 == 1 or 2 * (s[0] - s[1]) != 9 * (marks[1] - marks[0])


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def game_of(seed):
    out = []
    for _ in range(100000):
        x = next_random(seed) % 15
        out.append('?' if x < 5 else chr(ord('0') + x - 5))
    return ''.join(out)


def main():
    seed = [1927]
    games = [game_of(seed) for _ in range(20)]
    check = 0
    for i in range(1000):
        wins = sum_game(games[(check + i) % 20])
        check = (check * 31 + (1 if wins else 2)) % 1000000007
    print(f"1000 calls: checksum {check}")


main()
