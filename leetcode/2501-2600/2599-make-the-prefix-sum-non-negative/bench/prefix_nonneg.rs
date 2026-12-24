// LeetCode #2599: Make the Prefix Sum Non-negative
// -- the star arm in Rust, benched: the same scan and
// the same workload as prefix_nonneg.kara. The min-heap
// is a BinaryHeap of Reverse.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn make_pref_sum_non_negative(nums: &[i64]) -> i64 {
    let mut negatives: BinaryHeap<Reverse<i64>> = BinaryHeap::new();
    let mut sum: i64 = 0;
    let mut ops: i64 = 0;
    for &x in nums {
        sum += x;
        if x < 0 {
            negatives.push(Reverse(x));
        }
        while sum < 0 {
            sum -= negatives.pop().unwrap().0;
            ops += 1;
        }
    }
    ops
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide_random(seed: &mut i64) -> i64 {
    (next_random(seed) * 32768 + next_random(seed)) * 32768
        + next_random(seed)
}

fn main() {
    let mut seed: i64 = 2599;
    let mut check: i64 = 0;
    for _ in 0..10 {
        let nums: Vec<i64> = loop {
            let drawn: Vec<i64> = (0..100000)
                .map(|_| wide_random(&mut seed) % 2000000001 - 1000000000)
                .collect();
            if drawn.iter().sum::<i64>() >= 0 {
                break drawn;
            }
        };
        let got = make_pref_sum_non_negative(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("10 random cases of 100000 numbers: checksum {}", check);
}
