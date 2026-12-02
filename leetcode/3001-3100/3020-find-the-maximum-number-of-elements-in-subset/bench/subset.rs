// LeetCode #3020: Find the Maximum Number of Elements in Subset -- the
// bench twin of subset.kara: counts in a `HashMap`, and from each value
// above 1 the chain squared while two copies are there; the 1s any odd
// number.
use std::collections::HashMap;

fn maximum_length(nums: &[i64]) -> i64 {
    let mut counts: HashMap<i64, i64> = HashMap::new();
    for &x in nums {
        *counts.entry(x).or_insert(0) += 1;
    }
    let ones = counts.get(&1).cloned().unwrap_or(0);
    let mut best = (if ones % 2 == 1 { ones } else { ones - 1 }).max(1);
    for (&x, _) in counts.iter() {
        if x == 1 {
            continue;
        }
        let mut size = 0;
        let mut v = x;
        loop {
            let c = counts.get(&v).cloned().unwrap_or(0);
            if c == 0 {
                size -= 1;
                break;
            }
            if c == 1 || v > 1000000000 / v {
                size += 1;
                break;
            }
            size += 2;
            v = v * v;
        }
        best = best.max(size);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (50, 100000, 3i64);
    let mut seed = 3020;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..n).map(|_| {
            let base = 1 + next_random(&mut seed) % 2000;
            if next_random(&mut seed) % 4 == 0 { base * base } else { base }
        }).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + maximum_length(nums) + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, n, rounds, check);
}
