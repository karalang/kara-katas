# LeetCode #1453 mirror of the star arm.
import math

def count_inside(points, cx, cy, r):
    return sum(1 for x, y in points if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + 1e-9)

def num_points(points, r):
    best = 0
    for i, (xi, yi) in enumerate(points):
        best = max(best, count_inside(points, xi, yi, r))
        for j, (xj, yj) in enumerate(points):
            if i == j:
                continue
            dx, dy = xj - xi, yj - yi
            dist = math.hypot(dx, dy)
            if dist > 2 * r or dist == 0:
                continue
            h = math.sqrt(r * r - dist * dist / 4)
            mx, my = (xi + xj) / 2, (yi + yj) / 2
            ox, oy = -dy / dist * h, dx / dist * h
            best = max(best, count_inside(points, mx + ox, my + oy, r))
            best = max(best, count_inside(points, mx - ox, my - oy, r))
    return best

def main():
    shown = [num_points([[-2,0],[2,0],[0,2],[0,-2]], 2),
             num_points([[-3,0],[3,0],[2,6],[5,4],[0,9],[7,8]], 5),
             num_points([[0,0]], 1), num_points([[0,0],[3,0]], 1),
             num_points([[0,0],[0,0],[1,0]], 1)]
    print(" ".join(str(k) for k in shown))
    seed = 1453
    def nxt():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536
    big = [[nxt() % 101, nxt() % 101] for _ in range(300)]
    print(f"300 points: {num_points(big, 10)}")
    check = total = 0
    for _ in range(2000):
        n = 1 + nxt() % 12
        points = [[nxt() % 11 - 5, nxt() % 11 - 5] for _ in range(n)]
        r = 1 + nxt() % 5
        got = num_points(points, r)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")

if __name__ == "__main__":
    main()
