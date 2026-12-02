// LeetCode #3112 bench -- the ★ arm: Dijkstra with a smallest-first
// heap of (time, node), an arrival kept only while it is earlier than
// the node's deadline.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn minimum_time(n: usize, edges: &[[i64; 3]], disappear: &[i64]) -> Vec<i64> {
    let mut adjacent: Vec<Vec<(usize, i64)>> = vec![Vec::new(); n];
    for e in edges {
        adjacent[e[0] as usize].push((e[1] as usize, e[2]));
        adjacent[e[1] as usize].push((e[0] as usize, e[2]));
    }
    let mut time: Vec<i64> = vec![-1; n];
    time[0] = 0;
    let mut queue = BinaryHeap::new();
    queue.push(Reverse((0i64, 0usize)));
    while let Some(Reverse((t, u))) = queue.pop() {
        if t > time[u] {
            continue;
        }
        for &(v, length) in &adjacent[u] {
            let arrive = t + length;
            if arrive < disappear[v] && (time[v] == -1 || arrive < time[v]) {
                time[v] = arrive;
                queue.push(Reverse((arrive, v)));
            }
        }
    }
    time
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, m) = (4, 100000usize, 200000);
    let mut seed = 3112;
    let mut cases: Vec<(Vec<[i64; 3]>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let edges: Vec<[i64; 3]> = (0..m)
            .map(|_| {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                let u = (a * 32768 + b) % n as i64;
                let c = next_random(&mut seed);
                let d = next_random(&mut seed);
                let v = (c * 32768 + d) % n as i64;
                [u, v, 1 + next_random(&mut seed) % 1000]
            })
            .collect();
        let disappear: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % 10000).collect();
        cases.push((edges, disappear));
    }
    let mut check: i64 = 0;
    for (edges, disappear) in &cases {
        for t in minimum_time(n, edges, disappear) {
            check = (check * 31 + t + 1) % 1000000007;
        }
    }
    println!("{} graphs of {} nodes and {} edges: checksum {}", count, n, m, check);
}
