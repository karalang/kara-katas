# Bench for LeetCode #3710: the star arm
# on 60 cases of 90 points, coordinates in
# -1000..999 from the LCG seeded 3710,
# continuing across cases; generation is
# inside the timed region. Sink folds each
# answer with (check * 131 + ans) %
# 1000000007.


def dist(points, i, j):
    return (abs(points[i][0] - points[j][0])
            + abs(points[i][1] - points[j][1]))


def bipartite(points, d):
    n = len(points)
    color = [-1] * n
    for s in range(n):
        if color[s] >= 0:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for v in range(n):
                if v != u and dist(points, u, v) < d:
                    if color[v] == color[u]:
                        return False
                    if color[v] < 0:
                        color[v] = 1 - color[u]
                        stack.append(v)
    return True


def max_partition_factor(points):
    if len(points) < 3:
        return 0
    n = len(points)
    distances = sorted(
        dist(points, i, j)
        for i in range(n) for j in range(i + 1, n))
    lo, hi, best = 0, len(distances) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        if bipartite(points, distances[mid]):
            best = distances[mid]
            lo = mid + 1
        else:
            hi = mid - 1
    return best


def main():
    seed = 3710
    check = 0
    for _ in range(60):
        points = []
        for _ in range(90):
            seed = (seed * 1103515245 + 12345) % 2147483648
            x = seed // 65536 % 2000 - 1000
            seed = (seed * 1103515245 + 12345) % 2147483648
            y = seed // 65536 % 2000 - 1000
            points.append([x, y])
        check = (check * 131
                 + max_partition_factor(points)) % 1000000007
    print(f"60 cases: checksum {check}")


if __name__ == "__main__":
    main()
