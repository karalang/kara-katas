# LeetCode #1948: Delete Duplicate Folders in System -- the ★ arm in Python


def delete_duplicate_folder(paths):
    # the trie in one list, index 0 the root, each folder's subfolders by name
    children = [{}]
    for path in paths:
        at = 0
        for name in path:
            if name not in children[at]:
                children.append({})
                children[at][name] = len(children) - 1
            at = children[at][name]
    # each folder's signature, its subfolders' names and signatures in name
    # order, bottom up, as a subfolder always comes after its parent
    n = len(children)
    sig = [""] * n
    for u in range(n - 1, -1, -1):
        sig[u] = "".join(f"{name}({sig[v]})" for name, v in sorted(children[u].items()))
    seen = {}
    for u in range(1, n):
        if sig[u]:
            seen[sig[u]] = seen.get(sig[u], 0) + 1
    out = []
    stack = [(0, [])]
    while stack:
        u, path = stack.pop()
        for name, v in sorted(children[u].items()):
            if not sig[v] or seen.get(sig[v], 0) < 2:
                longer = path + [name]
                out.append(longer)
                stack.append((v, longer))
    return out


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(paths):
    s = sorted(delete_duplicate_folder(paths))
    return "[" + " ".join("/" + "/".join(p) for p in s) + "]"


def fold(paths):
    s = sorted(delete_duplicate_folder(paths))
    h = 0
    for p in s:
        for name in p:
            for b in name.encode():
                h = (h * 31 + b) % 1000000007
            h = (h * 31 + 1) % 1000000007
        h = (h * 31 + 2) % 1000000007
    return len(s), h


def random_paths(size, letters):
    paths = [[]]
    taken = [0]
    while len(paths) < size + 1:
        parent = next_random() % len(paths)
        start = next_random() % letters
        for k in range(letters):
            letter = (start + k) % letters
            if taken[parent] & (1 << letter) == 0:
                taken[parent] |= 1 << letter
                paths.append(paths[parent] + [chr(ord("a") + letter)])
                taken.append(0)
                break
    paths.pop(0)
    for i in range(len(paths) - 1, 0, -1):
        j = next_random() % (i + 1)
        paths[i], paths[j] = paths[j], paths[i]
    return paths


def main():
    global seed
    print(show([["a"], ["c"], ["d"], ["a", "b"], ["c", "b"], ["d", "a"]]))
    print(show([["a"], ["c"], ["a", "b"], ["c", "b"], ["a", "b", "x"], ["a", "b", "x", "y"], ["w"], ["w", "y"]]))
    print(show([["a", "b"], ["c", "d"], ["c"], ["a"]]))
    one = show([["a"]])
    twins = show([["a"], ["b"], ["a", "x"], ["b", "x"]])
    extra = show([["a"], ["b"], ["a", "x"], ["b", "x"], ["a", "x", "y"], ["b", "x", "y"], ["b", "w"]])
    depths = show([["p"], ["p", "q"], ["p", "q", "r"], ["s"], ["s", "r"]])
    once = show([["a"], ["a", "x"], ["a", "y"], ["a", "y", "z"], ["b"], ["b", "x"], ["b", "w"], ["b", "w", "z"]])
    print(one, twins, extra, depths, once)
    seed = 1948
    left, h = fold(random_paths(20000, 3))
    chains = []
    for top in ["a", "b"]:
        path = [top]
        chains.append(path[:])
        for _ in range(299):
            path.append("x")
            chains.append(path[:])
    chain_left, _ = fold(chains)
    print(f"the most: 20000 folders to {left}, checksum {h}; 600 in chains to {chain_left}")
    check = 0
    for _ in range(3000):
        size = 1 + next_random() % 12
        count, h = fold(random_paths(size, 2))
        check = (check * 31 + count * 7 + h) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
