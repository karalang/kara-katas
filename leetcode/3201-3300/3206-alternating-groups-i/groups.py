# LeetCode #3206 -- the indices arm in Python, mirrored line for line.


def number_of_alternating_groups(colors):
    n = len(colors)
    count = 0
    for i in range(n):
        left = colors[(i + n - 1) % n]
        right = colors[(i + 1) % n]
        if colors[i] != left and colors[i] != right:
            count += 1
    return count


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    cases = [[1, 1, 1], [0, 1, 0, 0, 1], [0, 1, 0], [0, 1, 0, 1, 0, 1], [1, 1, 1, 1]]
    print("[" + ", ".join(str(number_of_alternating_groups(c)) for c in cases) + "]")
    seed = [3206]
    alternating = [i % 2 for i in range(100)]
    pairs = [(i // 2) % 2 for i in range(100)]
    drawn = [next_random(seed) % 2 for _ in range(100)]
    print(f"[{number_of_alternating_groups(alternating)}, {number_of_alternating_groups(pairs)}, {number_of_alternating_groups(drawn)}]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random(seed) % 98
        odds = 2 + next_random(seed) % 4
        colors = [next_random(seed) % 2]
        for i in range(1, n):
            last = colors[i - 1]
            colors.append(last if next_random(seed) % odds == 0 else 1 - last)
        count = number_of_alternating_groups(colors)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"3000 random circles: group sum {total}, checksum {check}")


main()
