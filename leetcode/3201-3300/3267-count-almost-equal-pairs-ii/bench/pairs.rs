// LeetCode #3267 -- the bench, in Rust, the same as pairs.kara: sorted
// ascending, each number lists every value up to two swaps of its own
// digits make, itself included, in a fresh HashSet, and counts how many
// earlier numbers hold one of them from a HashMap.
use std::collections::{HashMap, HashSet};

fn value_of(digits: &[i64]) -> i64 {
    digits.iter().fold(0, |v, &d| v * 10 + d)
}

fn reachable(x: i64) -> HashSet<i64> {
    let mut digits: Vec<i64> = Vec::new();
    let mut rest = x;
    while rest > 0 {
        digits.push(rest % 10);
        rest /= 10;
    }
    digits.reverse();
    let d = digits.len();
    let mut values: HashSet<i64> = HashSet::new();
    values.insert(x);
    for i in 0..d {
        for j in i + 1..d {
            digits.swap(i, j);
            values.insert(value_of(&digits));
            for p in 0..d {
                for q in p + 1..d {
                    digits.swap(p, q);
                    values.insert(value_of(&digits));
                    digits.swap(p, q);
                }
            }
            digits.swap(i, j);
        }
    }
    values
}

fn count_pairs(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut seen: HashMap<i64, i64> = HashMap::new();
    let mut pairs = 0;
    for &x in &sorted {
        for v in reachable(x).iter() {
            pairs += seen.get(v).cloned().unwrap_or(0);
        }
        *seen.entry(x).or_insert(0) += 1;
    }
    pairs
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn shuffled(value: i64, swaps: i64, seed: &mut i64) -> i64 {
    let mut digits: Vec<i64> = value.to_string().chars().map(|c| c.to_digit(10).unwrap() as i64).collect();
    for _ in 0..swaps {
        let a = (next_random(seed) % digits.len() as i64) as usize;
        let b = (next_random(seed) % digits.len() as i64) as usize;
        digits.swap(a, b);
    }
    let result = digits.iter().fold(0, |v, &d| v * 10 + d);
    if result == 0 { value } else { result }
}

fn main() {
    // 10 arrays of 2000 numbers below 10^7, each up to four swaps of one
    // of a handful of 7-digit bases, all drawn before any is answered
    let mut seed = 3267;
    let bases = [1234567i64, 1100220, 1002003, 9876543, 5050505];
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..2000 {
            let base = bases[(next_random(&mut seed) % 5) as usize];
            let s = next_random(&mut seed) % 5;
            nums.push(shuffled(base, s, &mut seed));
        }
        cases.push(nums);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for nums in &cases {
        let pairs = count_pairs(nums);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    println!("10 arrays of 2000 numbers: pair sum {}, checksum {}", total, check);
}
