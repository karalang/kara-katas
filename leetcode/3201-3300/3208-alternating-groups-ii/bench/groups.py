# Mirror of groups.kara (the ★ arm) and its bench.


def number_of_alternating_groups(colors, k):
    n = len(colors)
    run = 1
    count = 0
    for i in range(1, n + k - 1):
        if colors[i % n] != colors[(i - 1) % n]:
            run += 1
        else:
            run = 1
        if i >= k - 1 and run >= k:
            count += 1
    return count


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3208]
    ks = [3, 5, 10, 50, 100, 500, 1000, 5000, 50000, 100000]
    circles = []
    for _ in range(10):
        colors = [next_random(seed) % 2]
        for i in range(1, 100000):
            last = colors[i - 1]
            colors.append(last if next_random(seed) % 20 == 0 else 1 - last)
        circles.append(colors)
    total = 0
    check = 0
    for _ in range(30):
        for t, colors in enumerate(circles):
            count = number_of_alternating_groups(colors, ks[t])
            total += count
            check = (check * 31 + count) % 1000000007
    print(f"10 circles of 100000 tiles, 30 rounds: group sum {total}, checksum {check}")


main()
