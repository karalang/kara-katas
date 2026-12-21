# LeetCode #1485 mirror of the star arm.
def clone_tree(val, left, right, random):
    n = len(val)
    mapping = {}
    cval = []
    stack = [0] if n else []
    while stack:
        node = stack.pop()
        mapping[node] = len(cval)
        cval.append(val[node])
        if right[node] >= 0: stack.append(right[node])
        if left[node] >= 0: stack.append(left[node])
    cleft = [-1]*n; cright = [-1]*n; crandom = [-1]*n
    for i in range(n):
        c = mapping[i]
        if left[i] >= 0: cleft[c] = mapping[left[i]]
        if right[i] >= 0: cright[c] = mapping[right[i]]
        if random[i] >= 0: crandom[c] = mapping[random[i]]
    inv = [-1]*n
    for i in range(n):
        inv[mapping[i]] = i
    out = []
    for i in range(n):
        c = mapping[i]
        out += [cval[c],
                inv[cleft[c]] if cleft[c] >= 0 else -1,
                inv[cright[c]] if cright[c] >= 0 else -1,
                inv[crandom[c]] if crandom[c] >= 0 else -1]
    return out

def main():
    show = lambda xs: ",".join(str(x) for x in xs)
    fold = lambda xs, c: __import__("functools").reduce(lambda c, x: (c*131 + x + 100) % 1000000007, xs, c)
    print(f"{show(clone_tree([1,4,7],[-1,2,-1],[1,-1,-1],[-1,2,-1]))} | "
          f"{show(clone_tree([1,2,3],[1,-1,-1],[2,-1,-1],[1,1,1]))} | "
          f"{show(clone_tree([1],[-1],[-1],[0]))}")
    seed = 42
    def nxt():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536
    n = 100000
    val = [nxt() % 1000 for _ in range(n)]
    left = [2*i+1 if 2*i+1 < n else -1 for i in range(n)]
    right = [2*i+2 if 2*i+2 < n else -1 for i in range(n)]
    random = [nxt() % (n+1) - 1 for _ in range(n)]
    print(f"100000 nodes: checksum {fold(clone_tree(val,left,right,random),0)}")
    seed = 1485
    check = 0
    for _ in range(2000):
        n = 1 + nxt() % 30
        val = [nxt() % 100 for _ in range(n)]
        left = [2*i+1 if 2*i+1 < n else -1 for i in range(n)]
        right = [2*i+2 if 2*i+2 < n else -1 for i in range(n)]
        random = [nxt() % (n+1) - 1 for _ in range(n)]
        check = fold(clone_tree(val,left,right,random), check)
        check = (check * 131 + 7) % 1000000007
    print(f"2000 random cases: checksum {check}")

if __name__ == "__main__":
    main()
