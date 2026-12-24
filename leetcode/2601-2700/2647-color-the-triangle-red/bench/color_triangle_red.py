# LeetCode #2647 bench -- Python mirror of the star
# arm on 16 triangles of side 800..1000 from the LCG
# at seed 2647, folded into the same checksum.


def color_red(n):
    ans = [[1, 1]]
    i = 2
    while i <= n:
        phase = (n - i) % 4
        if phase == 0:
            j = 1
            while j <= 2 * i - 1:
                ans.append([i, j])
                j += 2
        elif phase == 1:
            ans.append([i, 2])
        elif phase == 2:
            j = 3
            while j <= 2 * i - 1:
                ans.append([i, j])
                j += 2
        else:
            ans.append([i, 1])
        i += 1
    return ans


def fold(check, got):
    return (check * 131 + got) % 1000000007


def main():
    seed = 2647
    check = 0
    for _ in range(16):
        seed = (seed * 1103515245 + 12345) % 2147483648
        n = seed // 65536 % 201 + 800
        ans = color_red(n)
        check = fold(fold(check, n), len(ans))
        for cell in ans:
            check = fold(fold(check, cell[0]), cell[1])
    print(f"16 random cases: checksum {check}")


if __name__ == "__main__":
    main()
