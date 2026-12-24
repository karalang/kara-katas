#!/usr/bin/env python3
# LeetCode #3514 bench -- Python: the star
# arm (distinct values from a boolean
# present table, a boolean pair-XOR table,
# then the marked pairs walked against
# every distinct value, counting new
# triple XORs with an early stop at 2048)
# on 50 random cases of 1500 values in
# 1..=1500 from the LCG (seed 3514). Each
# case has roughly 940 distinct values, so
# the pair stage runs about 440000
# iterations and the triple XORs saturate
# all 2048 values. Generation is inside
# the timed region. The checksum folds in
# each answer.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3514
    check = 0
    for _case in range(50):
        nums = []
        for _i in range(1500):
            seed, r = next_random(seed)
            nums.append(1 + r % 1500)
        got = unique_xor_triplets(nums)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"50 random cases: checksum {check}")


if __name__ == "__main__":
    main()
