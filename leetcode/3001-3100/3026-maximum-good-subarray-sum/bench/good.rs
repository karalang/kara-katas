// LeetCode #3026: Maximum Good Subarray Sum -- the bench twin of
// good.kara: prefix sums, and a `HashMap` from each value to the least
// prefix sum met just before it.
use std::collections::HashMap;

fn maximum_subarray_sum(nums: &[i64], k: i64) -> i64 {
    let mut least: HashMap<i64, i64> = HashMap::new();
    let mut prefix = 0;
    let mut best: Option<i64> = None;
    for &x in nums {
        let before = prefix;
        match least.get(&x) {
            Some(&p) if p <= before => {}
            _ => {
                least.insert(x, before);
            }
        }
        prefix += x;
        for start in [x - k, x + k] {
            if let Some(&p) = least.get(&start) {
                let sum = prefix - p;
                best = Some(match best {
                    Some(b) => b.max(sum),
                    None => sum,
                });
            }
        }
    }
    best.unwrap_or(0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (20, 100000i64, 5i64);
    let mut seed = 3026;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n).map(|_| (next_random(&mut seed) % 20001 - 10000) * 50000).collect();
        let a = (next_random(&mut seed) % n) as usize;
        let b = (next_random(&mut seed) % n) as usize;
        let gap = (nums[a] - nums[b]).abs();
        cases.push((nums, if gap == 0 { 1 } else { gap }));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (nums, k) in cases.iter() {
            check = ((check * 31 + maximum_subarray_sum(nums, *k) + round) % 1000000007 + 1000000007) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, n, rounds, check);
}
