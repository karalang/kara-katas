#!/usr/bin/env python3
# LeetCode #3514: Number of Unique XOR
# Triplets II -- Python mirror of the star
# arm: distinct values from a boolean
# present table, a boolean pair-XOR table
# (a <= b in the distinct list), then the
# marked pairs walked against every
# distinct value, marking and counting
# each new triple XOR, stopping early
# once all 2048 are marked.


def unique_xor_triplets(nums):
    present = [False] * 2048
    for x in nums:
        present[x] = True
    distinct = [v for v in range(2048) if present[v]]
    if not distinct:
        return 0
    pair = [False] * 2048
    for i in range(len(distinct)):
        for j in range(i, len(distinct)):
            pair[distinct[i] ^ distinct[j]] = True
    triple = [False] * 2048
    count = 0
    for p in range(2048):
        if pair[p]:
            for c in distinct:
                t = p ^ c
                if not triple[t]:
                    triple[t] = True
                    count += 1
            if count == 2048:
                break
    return count


def fold_check(check, got):
    return (check * 131 + got % 1000000007) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    cases = [
        [1, 3],
        [6, 7, 8, 9],
        [1],
        [1, 1, 1],
        [1, 2],
        [1, 2, 3],
        [1, 2, 4, 8],
        [3, 5, 6],
        [1500],
        [1024, 1023],
        [1, 1500],
        [7, 7, 7, 7],
        [2, 4, 8, 16, 32],
        [1500, 1499],
        [1, 2, 3, 4, 5],
    ]
    shown = [unique_xor_triplets(c) for c in cases]
    print(" ".join(str(x) for x in shown))
    # the big line: 80 values in 1..=1500
    # from the LCG (seed 1234567). 80 keeps
    # the brute arm's cubic index loops
    # feasible on the same input.
    seed = 1234567
    big = []
    for _i in range(80):
        seed, r = next_random(seed)
        big.append(1 + r % 1500)
    print(f"big case: checksum {fold_check(0, unique_xor_triplets(big))}")
    # 1000 random cases from the LCG (seed
    # 3514): length in 1..=12 drawn first,
    # then values in 1..=15. Small n keeps
    # the brute arm feasible on the
    # identical generation.
    seed = 3514
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 12
        nums = []
        for _i in range(n):
            seed, r = next_random(seed)
            nums.append(1 + r % 15)
        check = fold_check(
            check, unique_xor_triplets(nums))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
