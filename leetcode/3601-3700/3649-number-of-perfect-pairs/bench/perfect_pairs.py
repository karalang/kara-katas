def main():
    seed = 3649
    check = 0
    for _ in range(20):
        mags = []
        for _ in range(20000):
            seed = (seed * 1103515245 + 12345) % 2147483648
            mags.append(abs((seed // 65536) % 2000001 - 1000000))
        mags.sort()
        ans = 0; right = 0
        for i, x in enumerate(mags):
            right = max(right, i + 1)
            while right < len(mags) and mags[right] <= 2 * x:
                right += 1
            ans += right - i - 1
        check = (check * 131 + ans) % 1000000007
    print(f"20 cases: checksum {check}")
main()
