#!/usr/bin/env python3
# LeetCode #3527 bench -- Python: the
# star arm (a set per day deduplicating,
# a dict counting days per word) on 20
# surveys of 1000 days x 100 responses,
# words drawn from a 32-word pool by the
# LCG (seed 3527). Generation is inside
# the timed region. The checksum folds in
# each survey's answer characters, then
# its length.


def find_common_response(responses):
    counts = {}
    for day in responses:
        for word in set(day):
            counts[word] = counts.get(word, 0) + 1
    best = ""
    best_count = 0
    for word, count in counts.items():
        if count > best_count or (
                count == best_count
                and word < best):
            best = word
            best_count = count
    return best


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


POOL = ["bad", "good", "great", "notsure",
        "ok", "fine", "poor", "meh",
        "awesome", "awful", "decent",
        "superb", "terrible", "average",
        "lovely", "dreadful", "pleasant",
        "horrible", "nice", "nasty",
        "happy", "sad", "glad", "sorry",
        "perfect", "broken", "smooth",
        "rough", "bright", "gloomy",
        "calm", "wild"]


def fold_answer(check, answer):
    folded = check
    for ch in answer:
        folded = (folded * 131
                  + ord(ch)) % 1000000007
    return (folded * 131
            + len(answer)) % 1000000007


def main():
    seed = 3527
    check = 0
    for _survey in range(20):
        responses = []
        for _day in range(1000):
            day = []
            for _entry in range(100):
                seed, r = next_random(seed)
                day.append(POOL[r % 32])
            responses.append(day)
        check = fold_answer(
            check,
            find_common_response(responses))
    print(f"20 surveys: checksum {check}")


if __name__ == "__main__":
    main()
