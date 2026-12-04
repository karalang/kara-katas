// LeetCode #3362 -- the bench in Rust, the ★ arm: a sweep from the left
// with the begun queries waiting in a `BinaryHeap` by where they end,
// furthest first; a place short of its value takes in the furthest.
use std::collections::BinaryHeap;

fn max_removal(nums: &Vec<i64>, queries: &Vec<Vec<i64>>) -> i64 {
    let n = nums.len();
    let mut order: Vec<(i64, i64)> = queries.iter().map(|q| (q[0], q[1])).collect();
    order.sort();
    let mut waiting: BinaryHeap<i64> = BinaryHeap::new();
    let mut ends = vec![0i64; n + 1];
    let mut reach = 0;
    let mut used = 0;
    let mut j = 0;
    for i in 0..n {
        reach -= ends[i];
        while j < order.len() && order[j].0 == i as i64 {
            waiting.push(order[j].1);
            j += 1;
        }
        while reach < nums[i] {
            match waiting.pop() {
                Some(far) if far >= i as i64 => {
                    reach += 1;
                    ends[far as usize + 1] += 1;
                    used += 1;
                }
                _ => return -1,
            }
        }
    }
    queries.len() as i64 - used
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 10^5 random ranges over 10^5 places, the constraints' most, drawn
    // once; then 28 rounds, the r-th with each place's value (i + r) % 4,
    // none above the place's reach
    let mut seed: i64 = 3362;
    let n: i64 = 100000;
    let mut queries: Vec<Vec<i64>> = Vec::new();
    for _ in 0..n {
        let a = next_random(&mut seed) % n;
        let b = next_random(&mut seed) % n;
        queries.push(vec![a.min(b), a.max(b)]);
    }
    let mut delta = vec![0i64; n as usize + 1];
    for q in &queries {
        delta[q[0] as usize] += 1;
        delta[q[1] as usize + 1] -= 1;
    }
    let mut full: Vec<i64> = Vec::new();
    let mut reach = 0;
    for i in 0..n as usize {
        reach += delta[i];
        full.push(reach);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..28i64 {
        let nums: Vec<i64> = (0..n).map(|i| ((i + r) % 4).min(full[i as usize])).collect();
        let got = max_removal(&nums, &queries);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    println!("28 rounds over 100000 ranges: sum {}, checksum {}", total, check);
}
