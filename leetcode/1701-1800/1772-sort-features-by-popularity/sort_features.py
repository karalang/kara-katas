#!/usr/bin/env python3
# LeetCode #1772: Sort Features by Popularity -- Python mirror of the
# star arm: mention counts in a dict, a second dict holding the last
# response each feature was counted in (so repeats inside one
# response count once), then a stable sort on the count descending.


def sort_features(features, responses):
    counts = {f: 0 for f in features}
    last_seen = {}
    for r, response in enumerate(responses):
        for w in response.split(" "):
            if w in counts and last_seen.get(w, -1) != r:
                last_seen[w] = r
                counts[w] += 1
    return sorted(features, key=lambda f: -counts[f])


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def feature_name(i):
    return "f" + chr(97 + i // 676) + chr(97 + (i // 26) % 26) + chr(97 + i % 26)


NOISE = ["the", "like", "wow", "very", "cool"]
POOL = ["a", "aa", "b", "lock", "locker", "touch", "cool",
        "cooler", "x", "xy", "feat", "feature"]


def show(ans):
    return "[" + ",".join(ans) + "]"


def fold_indices(ans, features, check):
    index_of = {f: i for i, f in enumerate(features)}
    check = (check * 131 + len(ans) + 2) % 1000000007
    for name in ans:
        check = (check * 131 + index_of[name] + 2) % 1000000007
    return check


def gen_case(seed):
    seed, r = next_random(seed)
    nf = 1 + r % 8
    seed, r = next_random(seed)
    start = r % 12
    features = [POOL[(start + i) % 12] for i in range(nf)]
    seed, r = next_random(seed)
    nr = r % 10
    responses = []
    for _ in range(nr):
        seed, r = next_random(seed)
        nw = 1 + r % 6
        words = []
        for _ in range(nw):
            seed, d = next_random(seed)
            kind = d % 10
            if kind < 7:
                words.append(features[(d // 10) % nf])
            elif kind < 9:
                f = features[(d // 10) % nf]
                words.append(f + "s" if d % 2 == 0 else "s" + f)
            else:
                words.append(NOISE[(d // 10) % 5])
        responses.append(" ".join(words))
    return seed, features, responses


def main():
    shown = [
        show(sort_features(["cooler", "lock", "touch"],
                           ["i like cooler cooler", "lock touch cool",
                            "locker like touch"])),
        show(sort_features(["a", "aa", "b", "c"],
                           ["a", "a a a a a", "b a", "b a", "b a", "b a", "c"])),
        show(sort_features(["lock", "locker"], ["locker lock", "locker"])),
        show(sort_features(["b", "a"], [])),
    ]
    print(" | ".join(shown))
    seed = 1772
    features = [feature_name(i) for i in range(1000)]
    responses = []
    for _ in range(100000):
        words = []
        for _ in range(6):
            seed, d = next_random(seed)
            if d % 10 == 0:
                words.append(NOISE[(d // 10) % 5])
            else:
                t = (d // 10) % 1000
                words.append(features[t * t // 1000])
        responses.append(" ".join(words))
    print(f"1000 features, 100000 responses: checksum "
          f"{fold_indices(sort_features(features, responses), features, 0)}")
    check = 0
    for _ in range(2000):
        seed, case_features, case_responses = gen_case(seed)
        check = fold_indices(sort_features(case_features, case_responses),
                             case_features, check)
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
