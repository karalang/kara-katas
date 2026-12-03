# Mirror of groups.kara (the ★ arm) and its bench.


def number_of_alternating_groups(colors):
    n = len(colors)
    count = 0
    for i in range(n):
        left = colors[(i + n - 1) % n]
        right = colors[(i + 1) % n]
        if colors[i] != left and colors[i] != right:
            count += 1
    return count


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3206]
    circles = []
    for _ in range(10000):
        circles.append([next_random(seed) % 2 for _ in range(100)])
    total = 0
    check = 0
    for _ in range(40):
        for colors in circles:
            count = number_of_alternating_groups(colors)
            total += count
            check = (check * 31 + count) % 1000000007
    print(f"10000 circles of 100 tiles, 40 rounds: group sum {total}, checksum {check}")


main()
