// LeetCode #3043 -- the bench twin of prefix.kara in Rust.
use std::collections::HashSet;

fn digit_count(x: i64) -> i64 {
    let mut count = 0;
    let mut rest = x;
    while rest > 0 {
        rest /= 10;
        count += 1;
    }
    count
}

fn longest_common_prefix(arr1: &[i64], arr2: &[i64]) -> i64 {
    let mut prefixes: HashSet<i64> = HashSet::new();
    for &x in arr1 {
        let mut p = x;
        while p > 0 {
            prefixes.insert(p);
            p /= 10;
        }
    }
    let mut best = 0;
    for &y in arr2 {
        let mut p = y;
        while p > 0 && !prefixes.contains(&p) {
            p /= 10;
        }
        best = best.max(digit_count(p));
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_list(seed: &mut i64, size: i64) -> Vec<i64> {
    let mut list = Vec::new();
    for _ in 0..size {
        let len = 5 + next_random(seed) % 4;
        let mut x = 0;
        for _ in 0..len {
            x = x * 10 + 1 + next_random(seed) % 9;
        }
        list.push(x);
    }
    list
}

fn main() {
    let (count, size, rounds) = (10, 50000, 5);
    let mut seed = 3043;
    let mut cases = Vec::new();
    for _ in 0..count {
        let arr1 = random_list(&mut seed, size);
        let arr2 = random_list(&mut seed, size);
        cases.push((arr1, arr2));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (arr1, arr2) in cases.iter() {
            check = (check * 31 + longest_common_prefix(arr1, arr2) + round) % 1000000007;
        }
    }
    println!("{} cases of {} numbers a side, {} rounds: checksum {}", count, size, rounds, check);
}
