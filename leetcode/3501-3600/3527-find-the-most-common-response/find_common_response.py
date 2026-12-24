#!/usr/bin/env python3
# LeetCode #3527: Find the Most Common
# Response -- Python mirror of the star
# arm: a set per day, a dict across days.
# A response counts once per day it
# appears on, so each day is first
# deduplicated into a set and every
# distinct word of the day bumps its
# day-count. The answer is the word with
# the largest day-count, ties broken by
# the lexicographically smallest word;
# the final scan applies both
# comparisons, so the result does not
# depend on dict order. The
# out-of-constraint empty survey (or one
# of empty days) answers "".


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
        "ok", "fine"]


def random_case(seed):
    seed, r = next_random(seed)
    days = 1 + r % 6
    responses = []
    for _day in range(days):
        seed, r = next_random(seed)
        entries = 1 + r % 8
        day = []
        for _entry in range(entries):
            seed, r = next_random(seed)
            day.append(POOL[r % 6])
        responses.append(day)
    return seed, responses


def big_case():
    seed = 1234567
    responses = []
    for _day in range(100):
        day = []
        for _entry in range(50):
            seed, r = next_random(seed)
            day.append(POOL[r % 6])
        responses.append(day)
    return responses


def fold_answer(check, answer):
    folded = check
    for ch in answer:
        folded = (folded * 131
                  + ord(ch)) % 1000000007
    return (folded * 131
            + len(answer)) % 1000000007


def main():
    cases = [
        [["good", "ok", "good", "ok"],
         ["ok", "bad", "good", "ok", "ok"],
         ["good"], ["bad"]],
        [["good", "ok", "good"],
         ["ok", "bad"], ["bad", "notsure"],
         ["great", "good"]],
        [["a"]],
        [["b", "a"]],
        [["z", "z", "z"], ["a"], ["a"]],
        [["good", "good"], ["bad", "bad"],
         ["good"]],
        [["ok"], ["ok"], ["bad"], ["bad"],
         ["great"]],
        [["aaaaaaaaaa", "b"], ["b"]],
        [["abc", "abd"], ["abd", "abc"],
         ["abe"]],
        [["only", "only", "only"]],
        [[], []],
        [["c", "b", "a"], ["a", "b"], ["b"]],
    ]
    shown = []
    for responses in cases:
        answer = find_common_response(responses)
        shown.append(answer if answer
                     else "(empty)")
    print(" ".join(shown))
    print(f"big case: checksum "
          f"{fold_answer(0, find_common_response(big_case()))}")
    # 1000 random cases from the LCG (seed
    # 3527), generated as in random_case,
    # each answer folded in by fold_answer.
    seed = 3527
    check = 0
    for _case in range(1000):
        seed, responses = random_case(seed)
        check = fold_answer(
            check,
            find_common_response(responses))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
