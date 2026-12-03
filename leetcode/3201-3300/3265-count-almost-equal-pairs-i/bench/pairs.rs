// LeetCode #3265 -- sorted ascending, a number is almost equal to an
// earlier, no larger one exactly when one swap of its own digits (or
// none) gives it: the larger has at least as many digits, and a swap
// that moves a 0 to the front shortens it. So each number lists every
// value its single swaps make, itself included, and counts how many
// earlier numbers hold one of them. O(n log n + n d^2)

use std::collections::{HashMap, HashSet};

fn swaps(x: i64) -> HashSet<i64> {
    // x and every value one exchange of two of its digits makes
    let digits: Vec<char> = x.to_string().chars().collect();
    let mut values: HashSet<i64> = HashSet::new();
    values.insert(x);
    for i in 0..digits.len() {
        for j in i + 1..digits.len() {
            let mut swapped = digits.clone();
            swapped.swap(i, j);
            values.insert(swapped.iter().collect::<String>().parse().unwrap());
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
        for v in swaps(x).iter() {
            pairs += seen.get(v).copied().unwrap_or(0);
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
    // value with up to swaps random pairs of its digits exchanged, its
    // leading zeros then dropped; never 0
    let mut digits: Vec<i64> = value.to_string().chars().map(|c| c.to_digit(10).unwrap() as i64).collect();
    for _ in 0..swaps {
        let a = (next_random(seed) % digits.len() as i64) as usize;
        let b = (next_random(seed) % digits.len() as i64) as usize;
        digits.swap(a, b);
    }
    let result = digits.iter().fold(0, |v, d| v * 10 + d);
    if result == 0 {
        value
    } else {
        result
    }
}

fn main() {
    // 4500 arrays of 100 numbers, the constraints' most, each number 0
    // to 2 random swaps of one of four 7-digit bases, all drawn before any
    // is answered
    let bases = [1000000i64, 1020304, 1234567, 9876500];
    let mut seed = 3265;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4500 {
        let nums: Vec<i64> = (0..100)
            .map(|_| {
                let b = bases[(next_random(&mut seed) % 4) as usize];
                let w = next_random(&mut seed) % 3;
                shuffled(b, w, &mut seed)
            })
            .collect();
        cases.push(nums);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for nums in &cases {
        let pairs = count_pairs(nums);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    println!("4500 arrays of 100 numbers: pair sum {}, checksum {}", total, check);
}
