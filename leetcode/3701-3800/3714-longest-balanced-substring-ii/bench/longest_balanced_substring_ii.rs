// Bench for LeetCode #3714: the star arm
// on 20 cases generated in the loop, each a
// 20000-character string over 'a'..'c' from
// the LCG seeded 3714 (state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536), continuing across cases.
// Each case splits by distinct count:
// longest run, per-pair prefix-difference
// maps with the third character as barrier,
// and a map from the pair of prefix
// differences to its first position;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "20 cases: checksum N".
//
use std::collections::HashMap;

fn pair_best(cs: &[char], x: char, y: char) -> i64 {
    let mut first: HashMap<i64, i64> = HashMap::new();
    first.insert(0, -1);
    let mut diff: i64 = 0;
    let mut best: i64 = 0;
    for i in 0..cs.len() {
        if cs[i] != x && cs[i] != y {
            first = HashMap::new();
            first.insert(0, i as i64);
            diff = 0;
        } else {
            if cs[i] == x {
                diff += 1;
            } else {
                diff -= 1;
            }
            if let Some(&j) = first.get(&diff) {
                if i as i64 - j > best {
                    best = i as i64 - j;
                }
            } else {
                first.insert(diff, i as i64);
            }
        }
    }
    best
}

fn longest_balanced(s: &str) -> i64 {
    let cs: Vec<char> = s.chars().collect();
    let mut best: i64 = 0;
    let mut run: i64 = 0;
    for i in 0..cs.len() {
        if i > 0 && cs[i] == cs[i - 1] {
            run += 1;
        } else {
            run = 1;
        }
        if run > best {
            best = run;
        }
    }
    for (x, y) in [('a', 'b'), ('a', 'c'), ('b', 'c')] {
        let got = pair_best(&cs, x, y);
        if got > best {
            best = got;
        }
    }
    let mut first: HashMap<(i64, i64), i64> = HashMap::new();
    first.insert((0, 0), -1);
    let (mut ca, mut cb, mut cc) = (0i64, 0i64, 0i64);
    for i in 0..cs.len() {
        if cs[i] == 'a' {
            ca += 1;
        } else if cs[i] == 'b' {
            cb += 1;
        } else {
            cc += 1;
        }
        let key = (ca - cb, ca - cc);
        if let Some(&j) = first.get(&key) {
            if i as i64 - j > best {
                best = i as i64 - j;
            }
        } else {
            first.insert(key, i as i64);
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let letters: Vec<char> = "abc".chars().collect();
    let mut seed: i64 = 3714;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut s = String::new();
        for _t in 0..20000 {
            let k = (next_random(&mut seed) % 3) as usize;
            s.push(letters[k]);
        }
        check = (check * 131
            + longest_balanced(&s)) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
