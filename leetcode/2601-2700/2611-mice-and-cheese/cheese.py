"""LeetCode #2611: Mice and Cheese -- the Python mirror of the ★ arm:
every cheese to the second mouse, then the k largest gains moved to the
first."""


def mice_and_cheese(reward1, reward2, k):
    gains = sorted(a - b for a, b in zip(reward1, reward2))
    total = sum(reward2)
    for gain in list(reversed(gains))[:k]:
        total += gain
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        ([1, 1, 3, 4], [4, 4, 1, 1], 2),
        ([1, 1], [1, 1], 2),
        ([5], [7], 1),
        ([5, 9, 2], [6, 1, 8], 0),
        ([10, 20, 30], [1, 2, 3], 1),
        ([3, 3, 3, 3], [3, 3, 3, 3], 2),
    ]
    for reward1, reward2, k in fixed:
        print(f"{show(reward1)}, {show(reward2)}, k {k} -> {mice_and_cheese(reward1, reward2, k)}")
    seed = [2611]
    for count, longest, top in [(2000, 10, 20), (3, 1000, 1000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = longest if count == 3 else next_random(seed) % longest + 1
            reward1 = [next_random(seed) % top + 1 for _ in range(n)]
            reward2 = [next_random(seed) % top + 1 for _ in range(n)]
            k = next_random(seed) % (n + 1)
            answer = mice_and_cheese(reward1, reward2, k)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} pairs of up to {longest} rewards to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
