# LeetCode #1899: Merge Triplets to Form Target Triplet --
# the ★ arm in Python


def merge_triplets(triplets, target):
    met = [False] * 3
    for t in triplets:
        if t[0] <= target[0] and t[1] <= target[1] and t[2] <= target[2]:
            for i in range(3):
                if t[i] == target[i]:
                    met[i] = True
    return met[0] and met[1] and met[2]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_triplets(n, top, seed):
    return [[1 + next_random(seed) % top for _ in range(3)] for _ in range(n)]


def show(b):
    return "true" if b else "false"


def main():
    print(f"{show(merge_triplets([[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]))} {show(merge_triplets([[3, 4, 5], [4, 5, 6]], [3, 2, 5]))} {show(merge_triplets([[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], [5, 5, 5]))}")
    five = [5, 5, 5]
    edges = [([[5, 5, 5]], five), ([[5, 6, 5]], five), ([[5, 1, 1], [1, 5, 1], [1, 1, 5]], five), ([[5, 6, 1], [1, 5, 5]], five), ([[1, 1, 1]], [2, 2, 2]), ([[5, 5, 6], [1, 1, 5]], five), ([[5, 5, 5], [5, 5, 5]], five)]
    print(" ".join(show(merge_triplets(*e)) for e in edges))
    seed = [1899]
    first = merge_triplets([[1000, 1000, 1000] for _ in range(100000)], [1000, 1000, 1000])
    random = random_triplets(100000, 1000, seed)
    target = [0, 0, 0]
    for k in range(100):
        for i in range(3):
            target[i] = max(target[i], random[k * 1000][i])
    second = merge_triplets(random, target)
    below = random_triplets(100000, 999, seed)
    third = merge_triplets(below, [1000, 1000, 1000])
    print(f"the most: {show(first)} {show(second)} {show(third)}")
    reached = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 8
        ts = random_triplets(n, 4, seed)
        target = random_triplets(1, 4, seed)[0]
        ok = merge_triplets(ts, target)
        if ok:
            reached += 1
        check = (check * 31 + n * 2 + (1 if ok else 0)) % 1000000007
    print(f"3000 random cases: {reached} reached, checksum {check}")


main()
