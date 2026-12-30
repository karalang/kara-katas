# LeetCode #3710: Maximum Partition Factor
# -- the star arm mirrored in Python.
# Binary search the sorted pair distances;
# a candidate d is feasible exactly when
# the graph of pairs closer than d is
# bipartite (stack two-colouring). The
# output is byte-identical to the Kara
# arms.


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


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_points(n, span, rng):
    points = []
    for _ in range(n):
        x = rng.next() % span - span // 2
        y = rng.next() % span - span // 2
        points.append([x, y])
    return points


def main():
    cases = [
        [[0, 0], [0, 2], [2, 0], [2, 2]],
        [[0, 0], [0, 1], [10, 0]],
        [[0, 0], [3, 4]],
        [[0, 0], [0, 0], [0, 0]],
        [[0, 0], [1, 0], [2, 0]],
        [[0, 0], [2, 0], [3, 0], [5, 0]],
        [[-5, -5], [5, 5], [5, -5], [-5, 5]],
        [[0, 0], [0, 3], [4, 0]],
        [[0, 0], [1, 1], [2, 2], [3, 3]],
        [[0, 0], [10, 0], [20, 0], [30, 0]],
        [[0, 0]],
        [],
        [[0, 0], [0, 0], [10, 0]],
        [[0, 0], [2, 2], [4, 4], [6, 6], [8, 8]],
    ]
    print(" ".join(str(max_partition_factor(c))
                   for c in cases))
    rng = Lcg(3710)
    big = 0
    for _ in range(20):
        big = fold(big, max_partition_factor(
            gen_points(16, 21, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3710)
    check = 0
    for _ in range(1000):
        n = 2 + rng.next() % 9
        check = fold(check, max_partition_factor(
            gen_points(n, 11, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
