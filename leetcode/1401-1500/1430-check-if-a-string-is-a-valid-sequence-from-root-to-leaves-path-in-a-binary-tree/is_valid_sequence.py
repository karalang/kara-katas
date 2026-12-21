#!/usr/bin/env python3
# LeetCode #1430: Valid Sequence from Root to Leaves -- Python mirror
# of the star arm: DFS stack of (node, index).

def is_valid_sequence(val, left, right, arr):
    if not val or not arr:
        return False
    stack = [(0, 0)]
    while stack:
        node, index = stack.pop()
        if val[node] != arr[index]:
            continue
        is_leaf = left[node] == -1 and right[node] == -1
        if is_leaf:
            if index == len(arr) - 1:
                return True
            continue
        if index == len(arr) - 1:
            continue
        if left[node] != -1:
            stack.append((left[node], index + 1))
        if right[node] != -1:
            stack.append((right[node], index + 1))
    return False


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def heap_tree(n, seed):
    val = []
    for _ in range(n):
        seed, r = next_random(seed)
        val.append(r % 2)
    left = [2 * i + 1 if 2 * i + 1 < n else -1 for i in range(n)]
    right = [2 * i + 2 if 2 * i + 2 < n else -1 for i in range(n)]
    return val, left, right, seed


def main():
    val = [0, 1, 0, 0, 1, 0, 1, 0, 0]
    left = [1, 3, 5, -1, 7, -1, -1, -1, -1]
    right = [2, 4, -1, 6, 8, -1, -1, -1, -1]
    shown = [
        is_valid_sequence(val, left, right, [0, 1, 0, 1]),
        is_valid_sequence(val, left, right, [0, 0, 1]),
        is_valid_sequence(val, left, right, [0, 1, 1]),
        is_valid_sequence([5], [-1], [-1], [5]),
        is_valid_sequence([5], [-1], [-1], [5, 5]),
    ]
    print(" ".join("true" if b else "false" for b in shown))
    seed = 1430
    big_val, big_left, big_right, seed = heap_tree(100000, seed)
    path = []
    node = 0
    while node != -1:
        path.append(big_val[node])
        node = big_left[node]
    flipped = path[:-1] + [1 - path[-1]]
    print(f"100000 nodes, path of {len(path)}: "
          f"{'true' if is_valid_sequence(big_val, big_left, big_right, path) else 'false'} "
          f"{'true' if is_valid_sequence(big_val, big_left, big_right, flipped) else 'false'}")
    check = 0
    total = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 31
        val, left, right, seed = heap_tree(n, seed)
        seed, r = next_random(seed)
        m = 1 + r % 6
        arr = []
        for _ in range(m):
            seed, r = next_random(seed)
            arr.append(r % 2)
        got = is_valid_sequence(val, left, right, arr)
        total += 1 if got else 0
        check = (check * 131 + (1 if got else 0)) % 1000000007
    print(f"2000 random cases: {total} valid, checksum {check}")


if __name__ == "__main__":
    main()
