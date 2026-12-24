#!/usr/bin/env python3
# LeetCode #3412 bench -- Python: the star arm (one stack of
# unmatched indices per letter; the closest unmatched
# mirror is the top of the mirror letter's stack) on 100
# queries from the LCG, each of length 100000 (the
# constraint maximum) over the full alphabet. The
# checksum folds in each answer.


def find_mirror_score(s):
    stacks = [[] for _ in range(26)]
    score = 0
    for i, ch in enumerate(s):
        c = ch - 97
        if stacks[25 - c]:
            score += i - stacks[25 - c].pop()
        else:
            stacks[c].append(i)
    return score


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3412
    check = 0
    for _ in range(100):
        s = bytearray()
        for _i in range(100000):
            seed, r = next_random(seed)
            s.append(97 + r % 26)
        check = (check * 131 + find_mirror_score(s)) % 1000000007
    print(f"100 queries: checksum {check}")


if __name__ == "__main__":
    main()
