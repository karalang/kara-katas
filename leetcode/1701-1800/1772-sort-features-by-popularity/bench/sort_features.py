#!/usr/bin/env python3
# LeetCode #1772 bench -- Python: the star arm (dict counts and
# last-seen response, stable sorted on count descending) on
# 10 rounds of 50000 responses of 6 words over 1000 features; words
# are noise 1 time in 10, else a feature skewed toward low indices
# (t*t//1000), all from the LCG.

NOISE = ["the", "like", "wow", "very", "cool"]


def sort_features(features, responses):
    counts = {f: 0 for f in features}
    last_seen = {}
    for r, response in enumerate(responses):
        for w in response.split(" "):
            if w in counts and last_seen.get(w, -1) != r:
                last_seen[w] = r
                counts[w] += 1
    return sorted(features, key=lambda f: -counts[f])


def feature_name(i):
    return "f" + chr(97 + i // 676) + chr(97 + (i // 26) % 26) + chr(97 + i % 26)


def main():
    features = [feature_name(i) for i in range(1000)]
    seed = 1772
    check = 0
    for _ in range(10):
        responses = []
        for _ in range(50000):
            words = []
            for _ in range(6):
                seed = (seed * 1103515245 + 12345) % 2147483648
                d = seed // 65536
                if d % 10 == 0:
                    words.append(NOISE[(d // 10) % 5])
                else:
                    t = (d // 10) % 1000
                    words.append(features[t * t // 1000])
            responses.append(" ".join(words))
        ans = sort_features(features, responses)
        check = (check * 131 + len(ans) + 2) % 1000000007
        for name in ans:
            idx = ((ord(name[1]) - 97) * 26 + (ord(name[2]) - 97)) * 26 \
                + (ord(name[3]) - 97)
            check = (check * 131 + idx + 2) % 1000000007
    print(f"10 rounds of 50000 responses, 1000 features: checksum {check}")


if __name__ == "__main__":
    main()
