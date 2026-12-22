// LeetCode #1836 bench -- Rust: the ★ arm's counting pass with a
// HashMap on 200 rounds of 100000 numbers from 0 to 10000, drawn
// from the LCG. The sink folds each round's kept length + kept sum.
use std::collections::HashMap;

fn delete_duplicates_unsorted(vals: &[i64]) -> Vec<i64> {
    let mut counts: HashMap<i64, i64> = HashMap::new();
    for &v in vals {
        *counts.entry(v).or_insert(0) += 1;
    }
    vals.iter().copied().filter(|v| counts[v] == 1).collect()
}

fn main() {
    let mut seed: i64 = 1836;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut arr = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            arr.push((seed / 65536) % 10001);
        }
        let kept = delete_duplicates_unsorted(&arr);
        let sum: i64 = kept.iter().sum();
        check = (check * 131 + kept.len() as i64 + sum) % 1000000007;
    }
    println!("200 rounds of 100000 numbers: checksum {}", check);
}
