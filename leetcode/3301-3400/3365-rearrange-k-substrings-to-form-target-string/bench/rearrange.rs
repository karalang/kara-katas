// LeetCode #3365 -- the bench in Rust, the ★ arm: s and t each cut into k
// pieces of the same length, counted in a `HashMap`, up for each piece of
// s and down for each piece of t, every count back at 0.
use std::collections::HashMap;

fn is_possible_to_rearrange(s: &String, t: &String, k: usize) -> bool {
    let m = s.len() / k;
    let mut counts: HashMap<String, i64> = HashMap::new();
    for i in (0..s.len()).step_by(m) {
        *counts.entry(s[i..i + m].to_string()).or_insert(0) += 1;
        *counts.entry(t[i..i + m].to_string()).or_insert(0) -= 1;
    }
    counts.values().all(|&c| c == 0)
}

// ---- the bench ---------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 2 * 10^5 letters from the first 3, the constraints' most, and t as
    // s's pieces of 40 letters in another order, both drawn once; then 30
    // passes over every piece length m that divides 2 * 10^5, answering
    // with k = n / m
    let mut seed: i64 = 3365;
    let n: usize = 200000;
    let mut s = String::new();
    for _ in 0..n {
        s.push((97 + next_random(&mut seed) % 3) as u8 as char);
    }
    let mut pieces: Vec<String> = (0..n / 40).map(|p| s[p * 40..p * 40 + 40].to_string()).collect();
    for i in (1..pieces.len()).rev() {
        let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
        pieces.swap(i, j);
    }
    let t = pieces.join("");
    let lengths: Vec<usize> = (1..n + 1).filter(|m| n % m == 0).collect();
    let mut count = 0;
    let mut check: i64 = 0;
    for _ in 0..30 {
        for &m in &lengths {
            let got = is_possible_to_rearrange(&s, &t, n / m);
            if got {
                count += 1;
            }
            check = (check * 31 + if got { 2 } else { 1 }) % 1000000007;
        }
    }
    println!("{} rounds over 200000 letters: {} true, checksum {}", 30 * lengths.len(), count, check);
}
