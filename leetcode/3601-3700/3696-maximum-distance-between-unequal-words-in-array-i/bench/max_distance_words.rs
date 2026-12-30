// Bench for LeetCode #3696: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3696 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is an
// array of 100 words, the secondary constraint
// ceiling, each word "b" when the draw is a
// multiple of 8 and "a" otherwise, so about
// twelve words in a hundred are "b", the
// endpoints usually match, and the answer
// shrinks in from 100 by the run of "a"s at the
// nearer end (answers run from 57 to 100, with
// 4357 of the 20000 answering the full 100).
// Each case runs the two endpoint scans --
// first index differing from the last word,
// last index differing from the first -- and
// takes the wider span; generation is inside
// the timed region for every implementation.
// The sink folds each answer with
// fold(check, ans), where fold(check, v) =
// (check * 131 + v) % 1000000007, and prints
// "20000 cases: checksum N".

fn max_distance_words(words: &[String]) -> i64 {
    let n = words.len();
    if n < 2 {
        return 0;
    }
    let mut best: i64 = 0;
    for i in 0..n {
        if words[i] != words[n - 1] {
            best = (n - i) as i64;
            break;
        }
    }
    for j in (0..n).rev() {
        if words[j] != words[0] {
            if (j + 1) as i64 > best {
                best = (j + 1) as i64;
            }
            break;
        }
    }
    best
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3696;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut words: Vec<String> =
            Vec::new();
        for _i in 0..100 {
            if next_random(&mut state) % 8 == 0 {
                words.push("b".to_string());
            } else {
                words.push("a".to_string());
            }
        }
        check = fold(check,
            max_distance_words(&words));
    }
    println!("20000 cases: checksum {}", check);
}
