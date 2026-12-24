#!/usr/bin/env python3
# LeetCode #3491 bench -- Python: the star arm
# (digit-trie arena, children rows of 10 plus
# terminal flags; insert each number, detecting a
# walk through a terminal node, a duplicate end,
# or an end on a node with children) on 200 cases
# of n = 5000 length-10 digit strings from the LCG
# (seed 3491; equal-length strings can only
# conflict by being equal, so prefix collisions
# are rare and the full trie is built).
# Generation is inside the timed region. The
# checksum folds in each answer as 1 or 0.


def phone_prefix(numbers):
    children = [[-1] * 10]
    terminal = [False]
    for s in numbers:
        node = 0
        for c in s:
            if terminal[node]:
                return False
            d = ord(c) - 48
            if children[node][d] == -1:
                children[node][d] = len(children)
                children.append([-1] * 10)
                terminal.append(False)
            node = children[node][d]
        if terminal[node]:
            return False
        for d in range(10):
            if children[node][d] != -1:
                return False
        terminal[node] = True
    return True


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3491
    check = 0
    for _case in range(200):
        numbers = []
        for _i in range(5000):
            chars = []
            for _j in range(10):
                seed, r = next_random(seed)
                chars.append(str(r % 10))
            numbers.append("".join(chars))
        bit = 1 if phone_prefix(numbers) else 0
        check = (check * 131 + bit) % 1000000007
    print(f"200 random cases: checksum {check}")


if __name__ == "__main__":
    main()
