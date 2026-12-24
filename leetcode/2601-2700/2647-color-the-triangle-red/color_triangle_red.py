# LeetCode #2647: Color the Triangle Red -- Python
# mirror of the star arm (color_triangle_red.kara):
# the four-row cycle anchored at the bottom row,
# plus the apex (1, 1), emitted in row order.
# Output is byte-identical to the Kara arm's.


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def fold(check, got):
    return (check * 131 + got) % 1000000007


def fold_answer(check, n, ans):
    c = fold(fold(check, n), len(ans))
    for cell in ans:
        c = fold(fold(c, cell[0]), cell[1])
    return c


def main():
    for n in [1, 2, 3, 4, 5]:
        print(f"n={n} -> {color_red(n)}")
    seed = [2647]
    total = 0
    check = 0
    for _ in range(12):
        n = next_random(seed) % 801 + 200
        ans = color_red(n)
        total += len(ans)
        check = fold_answer(check, n, ans)
    print(f"big sweep: 12 triangles of side 200..1000: "
          f"total {total}, checksum {check}")
    total = 0
    check = 0
    for _ in range(2000):
        n = next_random(seed) % 40 + 1
        ans = color_red(n)
        total += len(ans)
        check = fold_answer(check, n, ans)
    print(f"2000 random triangles: total {total}, "
          f"checksum {check}")


if __name__ == "__main__":
    main()
