// LeetCode #2473 bench -- Rust: the star arm (one
// multi-source Dijkstra seeded at every city's apple
// price, roads priced (k + 1) times their cost) on 300
// random cases from the LCG at the constraint limits:
// 1000 cities, 2000 road attempts (self-loops skipped,
// repeats allowed), road costs and apple prices
// 1..32768 (the LCG output range, shifted by one),
// k 1..100.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_cost(n: i64, roads: &[Vec<i64>], apple_cost: &[i64], k: i64) -> Vec<i64> {
    let mut adj: Vec<Vec<(i64, i64)>> = vec![Vec::new(); n as usize];
    for r in roads {
        adj[(r[0] - 1) as usize].push((r[1] - 1, r[2]));
        adj[(r[1] - 1) as usize].push((r[0] - 1, r[2]));
    }
    let mut answer: Vec<i64> = apple_cost.to_vec();
    let mut heap: BinaryHeap<Reverse<(i64, i64)>> = BinaryHeap::new();
    for i in 0..n {
        heap.push(Reverse((answer[i as usize], i)));
    }
    while let Some(Reverse((d, u))) = heap.pop() {
        if d == answer[u as usize] {
            for &(v, w) in &adj[u as usize] {
                let nd = d + (k + 1) * w;
                if nd < answer[v as usize] {
                    answer[v as usize] = nd;
                    heap.push(Reverse((nd, v)));
                }
            }
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2473;
    let mut check: i64 = 0;
    for _ in 0..300 {
        let n: i64 = 1000;
        let mut roads: Vec<Vec<i64>> = Vec::new();
        for _ in 0..2000 {
            let a = 1 + next_random(&mut seed) % n;
            let b = 1 + next_random(&mut seed) % n;
            let w = 1 + next_random(&mut seed);
            if a != b {
                roads.push(vec![a, b, w]);
            }
        }
        let mut apple_cost: Vec<i64> = Vec::new();
        for _ in 0..n {
            apple_cost.push(1 + next_random(&mut seed));
        }
        let k = 1 + next_random(&mut seed) % 100;
        for got in min_cost(n, &roads, &apple_cost, k) {
            check = (check * 131 + got) % 1000000007;
        }
    }
    println!("300 random cases: checksum {}", check);
}
