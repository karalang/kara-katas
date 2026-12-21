#!/usr/bin/env python3
# LeetCode #1426 bench -- Python: the star arm (set membership) on 200
# rounds of 100000 numbers from 0 to 10000, drawn from the LCG.

def count_elements(arr):
    seen = set(arr)
    return sum(1 for x in arr if x + 1 in seen)


def main():
    seed = 1426
    check = 0
    for _ in range(200):
        arr = []
        for _ in range(100000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            arr.append((seed // 65536) % 10001)
        check = (check * 131 + count_elements(arr)) % 1000000007
    print(f"200 rounds of 100000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
