// LeetCode #3266 -- the bench, in Rust: the same two phases as
// state.kara, a min-heap of (value, index) while the smallest times the
// multiplier stays within the largest starting value, then the k left
// shared round-robin over the sorted values, with fast powers mod
// 10^9 + 7.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

const MOD: i64 = 1000000007;

fn power(base: i64, exponent: i64) -> i64 {
    let mut result = 1;
    let mut b = base % MOD;
    let mut e = exponent;
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % MOD;
        }
        b = b * b % MOD;
        e /= 2;
    }
    result
}

fn get_final_state(nums: &[i64], k: i64, multiplier: i64) -> Vec<i64> {
    if multiplier == 1 {
        return nums.to_vec();
    }
    let n = nums.len() as i64;
    let top = *nums.iter().max().unwrap();
    let mut queue: BinaryHeap<Reverse<(i64, usize)>> = BinaryHeap::new();
    for (i, &v) in nums.iter().enumerate() {
        queue.push(Reverse((v, i)));
    }
    let mut left = k;
    while left > 0 {
        let Reverse((v, i)) = *queue.peek().unwrap();
        if v * multiplier > top {
            break;
        }
        queue.pop();
        queue.push(Reverse((v * multiplier, i)));
        left -= 1;
    }
    let order: Vec<(i64, usize)> = queue.into_sorted_vec().into_iter().rev().map(|Reverse(p)| p).collect();
    let mut state = vec![0i64; nums.len()];
    for (rank, &(v, i)) in order.iter().enumerate() {
        let times = left / n + if (rank as i64) < left % n { 1 } else { 0 };
        state[i] = v % MOD * power(multiplier, times) % MOD;
    }
    state
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100 arrays of 5000 values from 1 to 10^9, spread over every order of
    // magnitude so that the first phase runs long, each with k = 10^9 and
    // a multiplier of 2 or 3, all drawn before any is answered
    let mut seed = 3266;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..100 {
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..5000 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            let digits = 1 + next_random(&mut seed) % 9;
            let mut bound = 1i64;
            for _ in 0..digits {
                bound *= 10;
            }
            nums.push(1 + (a * 32768 + b) % bound);
        }
        cases.push((nums, 2 + next_random(&mut seed) % 2));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (nums, multiplier) in &cases {
        for x in get_final_state(nums, 1000000000, *multiplier) {
            total += x;
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("100 arrays of 5000 values, k = 10^9: value sum {}, checksum {}", total, check);
}
