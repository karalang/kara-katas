// LeetCode #2949: Count Beautiful Substrings II -- Rust mirror of
// beauty.kara (★): each prefix counted in a `HashMap` keyed by its
// balance and its vowels modulo the least `m` whose square `k` divides.
use std::collections::HashMap;

fn beautiful_substrings(s: &str, k: i64) -> i64 {
    let mut m = 1;
    while m * m % k != 0 {
        m += 1;
    }
    let mut seen: HashMap<(i64, i64), i64> = HashMap::new();
    seen.insert((0, 0), 1);
    let mut balance = 0i64;
    let mut vowels = 0i64;
    let mut count = 0;
    for c in s.chars() {
        if "aeiou".contains(c) {
            balance += 1;
            vowels += 1;
        } else {
            balance -= 1;
        }
        let key = (balance, vowels % m);
        let before = seen.get(&key).cloned().unwrap_or(0);
        count += before;
        seen.insert(key, before + 1);
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 100;
    let rounds = 3;
    let alphabet: Vec<char> = "abecidofug".chars().collect();
    let mut seed = 2949;
    let mut cases: Vec<(String, i64)> = Vec::new();
    for _ in 0..count {
        let text: String = (0..50000).map(|_| alphabet[(next_random(&mut seed) % 10) as usize]).collect();
        let k = 1 + next_random(&mut seed) % 1000;
        cases.push((text, k));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (text, k) in cases.iter() {
            check = (check * 31 + beautiful_substrings(text, *k) + round) % 1000000007;
        }
    }
    println!("{count} strings of 50000 letters, {rounds} rounds: checksum {check}");
}
