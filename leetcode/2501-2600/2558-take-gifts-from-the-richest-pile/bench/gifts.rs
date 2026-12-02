// LeetCode #2558 bench, Rust: the ★ arm (a BinaryHeap of the piles, the
// richest cut to its square root each second) over 200 cases of 1000
// piles, 5 passes.

use std::collections::BinaryHeap;

fn pick_gifts(gifts: &[i64], k: i64) -> i64 {
    let mut piles: BinaryHeap<i64> = gifts.iter().copied().collect();
    for _ in 0..k {
        if let Some(richest) = piles.pop() {
            piles.push(richest.isqrt());
        }
    }
    piles.iter().sum()
}

fn main() {
    let mut seed: i64 = 2558;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let cases: Vec<Vec<i64>> = (0..200)
        .map(|_| {
            (0..1000)
                .map(|_| {
                    let a = next_random();
                    (a * 32768 + next_random()) % 1000000000 + 1
                })
                .collect()
        })
        .collect();
    let n = cases.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..5 {
        let start = check % n;
        let k = 1000 + pass * 500;
        for i in 0..n {
            let a = pick_gifts(&cases[((start + i) % n) as usize], k);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    println!("5 passes over 200 cases of 1000 piles: checksum {check}");
}
