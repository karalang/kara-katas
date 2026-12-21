# LeetCode #1443 bench -- Python: recursive DFS, same workload.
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

seed = 1443
check = 0
edges = [[(i - 1) // 2, i] for i in range(1, 100000)]
for _ in range(50):
    apples = []
    for _ in range(100000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        apples.append((seed // 65536) % 7 == 0)
    check = (check * 131 + min_time(100000, edges, apples)) % 1000000007
print(f"50 rounds of 100000 nodes: checksum {check}")
