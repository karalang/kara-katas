# LeetCode #3208 -- the runs arm in Python, mirrored line for line.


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(n, odds, seed):
    colors = [next_random(seed) % 2]
    for i in range(1, n):
        last = colors[i - 1]
        colors.append(last if next_random(seed) % odds == 0 else 1 - last)
    return colors


def main():
    cases = [([0, 1, 0, 1, 0], 3), ([0, 1, 0, 0, 1, 0, 1], 6), ([1, 1, 0, 1], 4), ([0, 1, 0, 1], 4), ([0, 1, 0, 1, 0], 5)]
    print("[" + ", ".join(str(number_of_alternating_groups(c, k)) for c, k in cases) + "]")
    seed = [3208]
    alternating = [i % 2 for i in range(100000)]
    rare = draw(100000, 50, seed)
    often = draw(100000, 4, seed)
    print(f"[{number_of_alternating_groups(alternating, 100000)}, {number_of_alternating_groups(rare, 20)}, {number_of_alternating_groups(often, 3)}]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random(seed) % 58
        odds = 2 + next_random(seed) % 8
        k = 3 + next_random(seed) % (n - 2)
        count = number_of_alternating_groups(draw(n, odds, seed), k)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"3000 random circles: group sum {total}, checksum {check}")


main()
