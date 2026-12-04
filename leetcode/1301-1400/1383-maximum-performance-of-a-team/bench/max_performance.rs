// LeetCode #1383 bench -- Rust: the ★ arm: the engineers taken from the
// most efficient down; the fastest k so far kept in a min-heap that gives
// up its slowest when a k + 1-th joins.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn max_performance(n: i32, speed: &[i32], efficiency: &[i32], k: i32) -> i32 {
    let mut order: Vec<usize> = (0..n as usize).collect();
    order.sort_by(|&a, &b| efficiency[b].cmp(&efficiency[a]));
    let mut fastest: BinaryHeap<Reverse<i64>> = BinaryHeap::new();
    let mut total: i64 = 0;
    let mut best: i64 = 0;
    for &i in &order {
        fastest.push(Reverse(speed[i] as i64));
        total += speed[i] as i64;
        if fastest.len() > k as usize {
            total -= fastest.pop().unwrap().0;
        }
        best = best.max(total * efficiency[i] as i64);
    }
    (best % 1000000007) as i32
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide_random(seed: &mut i64) -> i64 {
    let a = next_random(seed);
    a * 32768 + next_random(seed)
}

fn main() {
    let n: i64 = 100000;
    let mut seed: i64 = 1383;
    let mut speed: Vec<i32> = Vec::new();
    let mut efficiency: Vec<i32> = Vec::new();
    for _ in 0..n {
        speed.push((1 + next_random(&mut seed) % 100000) as i32);
        efficiency.push((1 + wide_random(&mut seed) % 100000000) as i32);
    }
    let mut check: i64 = 0;
    for _ in 0..40 {
        seed = (seed + check) % 2147483648;
        let who = (wide_random(&mut seed) % n) as usize;
        speed[who] = (1 + next_random(&mut seed) % 100000) as i32;
        efficiency[who] = (1 + wide_random(&mut seed) % 100000000) as i32;
        let k = 1 + wide_random(&mut seed) % n;
        check = (check * 131 + max_performance(n as i32, &speed, &efficiency, k as i32) as i64) % 1000000007;
    }
    println!("40 rounds over 10^5 engineers: checksum {}", check);
}
