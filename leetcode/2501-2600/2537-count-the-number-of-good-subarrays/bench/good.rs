// LeetCode #2537 bench, Rust: the ★ arm (a sliding window over a count of
// each value, a std HashMap) over 40 arrays of 100000 values, 10 passes.
use std::collections::HashMap;

fn count_good(nums: &[i64], k: i64) -> i64 {
    let mut counts: HashMap<i64, i64> = HashMap::new();
    let mut pairs = 0;
    let mut left = 0;
    let mut good = 0;
    for &x in nums {
        let c = counts.entry(x).or_insert(0);
        pairs += *c;
        *c += 1;
        while pairs >= k {
            let d = counts.get_mut(&nums[left]).unwrap();
            *d -= 1;
            pairs -= *d;
            left += 1;
        }
        good += left as i64;
    }
    good
}

fn main() {
    let mut seed: i64 = 2537;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..40 {
        let nums: Vec<i64> = (0..100000).map(|_| next_random() % 2000 + 1).collect();
        let a = next_random();
        let b = next_random();
        cases.push((nums, (a * 32768 + b) % 200000 + 1));
    }
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = (check % 40) as usize;
        for i in 0..40 {
            let (nums, k) = &cases[(start + i) % 40];
            check = (check * 131 + count_good(nums, *k) + pass) % 1000000007;
        }
    }
    println!("10 passes over 40 arrays of 100000 values: checksum {}", check);
}
