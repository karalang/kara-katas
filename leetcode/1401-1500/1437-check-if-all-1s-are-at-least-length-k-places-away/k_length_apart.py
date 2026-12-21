# LeetCode #1437 mirror of the star arm.
def k_length_apart(nums, k):
    last = -1
    for i, x in enumerate(nums):
        if x == 1:
            if last >= 0 and i - last - 1 < k:
                return False
            last = i
    return True

def main():
    shown = [k_length_apart([1,0,0,0,1,0,0,1],2), k_length_apart([1,0,0,1,0,1],2),
             k_length_apart([1,1,1,1,1],0), k_length_apart([0,1,0,1],1),
             k_length_apart([1],0), k_length_apart([0,0],5)]
    print(" ".join(str(b).lower() for b in shown))
    big = [1 if i % 10 == 0 else 0 for i in range(100000)]
    print(f"100000 numbers: {str(k_length_apart(big, 9)).lower()}")
    seed = 1437
    def nxt():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536
    check = total = 0
    for _ in range(2000):
        n = 1 + nxt() % 40
        nums = [1 if nxt() % 3 == 0 else 0 for _ in range(n)]
        k = nxt() % 6
        got = k_length_apart(nums, k)
        total += got
        check = (check * 131 + (1 if got else 0)) % 1000000007
    print(f"2000 random cases: {total} true, checksum {check}")

if __name__ == "__main__":
    main()
