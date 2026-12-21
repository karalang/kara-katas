#!/usr/bin/env python3
# LeetCode #1430 bench -- Python: the star arm (DFS stack) on 50 rounds
# of a 100000-node heap tree with 0/1 values against a fixed 17-long
# sequence, LCG-drawn.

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


def main():
    seed = 1430
    arr = []
    for _ in range(17):
        seed = (seed * 1103515245 + 12345) % 2147483648
        arr.append((seed // 65536) % 2)
    n = 100000
    left = [2 * i + 1 if 2 * i + 1 < n else -1 for i in range(n)]
    right = [2 * i + 2 if 2 * i + 2 < n else -1 for i in range(n)]
    check = 0
    for _ in range(50):
        val = []
        for _ in range(n):
            seed = (seed * 1103515245 + 12345) % 2147483648
            val.append((seed // 65536) % 2)
        got = is_valid_sequence(val, left, right, arr)
        check = (check * 131 + (1 if got else 0)) % 1000000007
    print(f"50 rounds of 100000 nodes: checksum {check}")


if __name__ == "__main__":
    main()
