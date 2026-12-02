// LeetCode #3137 -- the ★ arm in Rust: n / k blocks less the count of the
// most frequent block, the blocks tallied in a HashMap keyed by an owned
// copy of the block's text.
use std::collections::HashMap;

fn minimum_operations_to_make_k_periodic(word: &str, k: usize) -> i64 {
    let blocks = word.len() / k;
    let mut counts: HashMap<String, i64> = HashMap::new();
    for b in 0..blocks {
        *counts.entry(word[b * k..(b + 1) * k].to_string()).or_insert(0) += 1;
    }
    blocks as i64 - counts.values().max().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn word(blocks: usize, k: usize, kinds: i64, letters: i64, seed: &mut i64) -> String {
    let pool: Vec<String> = (0..kinds)
        .map(|_| (0..k).map(|_| (97 + next_random(seed) % letters) as u8 as char).collect())
        .collect();
    let mut out = String::new();
    for _ in 0..blocks {
        out.push_str(&pool[(next_random(seed) % kinds) as usize]);
    }
    out
}

fn main() {
    let ks = [1usize, 2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100];
    let mut seed = 3137i64;
    let words: Vec<String> = ks.iter().map(|&k| word(100000 / k, k, 20, 3, &mut seed)).collect();
    let mut check = 0i64;
    for _ in 0..120 {
        for (w, &k) in words.iter().zip(ks.iter()) {
            check = (check * 31 + minimum_operations_to_make_k_periodic(w, k)) % 1000000007;
        }
    }
    println!("12 words of 100000 letters, 120 rounds: checksum {check}");
}
