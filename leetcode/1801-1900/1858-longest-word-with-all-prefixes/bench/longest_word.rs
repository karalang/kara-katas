// LeetCode #1858 bench -- Rust: the ★ arm (HashSet of words, prefix
// slices looked up) on 200 rounds of 20000 prefix-chain words: 2000
// length-10 bases over a..z drawn from the LCG, all prefixes emitted.
use std::collections::HashSet;

fn longest_word<'a>(words: &'a [String]) -> &'a str {
    let seen: HashSet<&str> = words.iter().map(|w| w.as_str()).collect();
    let mut best = "";
    for w in words {
        if (1..=w.len()).all(|i| seen.contains(&w[..i]))
            && (w.len() > best.len() || (w.len() == best.len() && w.as_str() < best))
        {
            best = w;
        }
    }
    best
}

fn main() {
    let mut seed: i64 = 1858;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut words: Vec<String> = Vec::with_capacity(20000);
        for _ in 0..2000 {
            let mut base = String::with_capacity(10);
            for _ in 0..10 {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                base.push((b'a' + ((seed / 65536) % 26) as u8) as char);
            }
            for i in 1..=10 {
                words.push(base[..i].to_string());
            }
        }
        let got = longest_word(&words);
        check = (check * 131 + got.len() as i64 + 1) % 1000000007;
        for b in got.bytes() {
            check = (check * 131 + b as i64) % 1000000007;
        }
    }
    println!("200 rounds of 20000 words: checksum {}", check);
}
