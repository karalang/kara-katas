# LeetCode #1443 mirror of the star arm.
import sys
sys.setrecursionlimit(1000000)

def min_time(n, edges, has_apple):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    def dfs(node, parent):
        total = 0
        for nxt in adj[node]:
            if nxt != parent:
                total += dfs(nxt, node)
        if node != 0 and (total > 0 or has_apple[node]):
            return total + 2
        return total
    return dfs(0, -1)

def main():
    e7 = [[0,1],[0,2],[1,4],[1,5],[2,3],[2,6]]
    F, T = False, True
    shown = [min_time(7, e7, [F,F,T,F,T,T,F]), min_time(7, e7, [F,F,T,F,F,T,F]),
             min_time(7, e7, [F]*7), min_time(1, [], [T]),
             min_time(4, [[0,1],[1,2],[2,3]], [F,F,F,T])]
    print(" ".join(str(k) for k in shown))
    n = 100000
    edges = [[(i - 1) // 2, i] for i in range(1, n)]
    apples = [i % 7 == 0 and i > 0 for i in range(n)]
    print(f"100000 nodes: {min_time(n, edges, apples)}")
    seed = 1443
    def nxt():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536
    check = total = 0
    for _ in range(2000):
        n = 1 + nxt() % 30
        edges = [[nxt() % i, i] for i in range(1, n)]
        apples = [nxt() % 3 == 0 for _ in range(n)]
        got = min_time(n, edges, apples)
        total += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {total} in all, checksum {check}")

if __name__ == "__main__":
    main()
