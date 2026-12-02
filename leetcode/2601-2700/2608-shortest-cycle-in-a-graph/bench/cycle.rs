// LeetCode #2608: Shortest Cycle in a Graph -- the ★ arm in Rust, benched:
// the same breadth-first search from every vertex, and the same workload
// as cycle.kara.

use std::collections::VecDeque;

fn find_shortest_cycle(n: i64, edges: &[(i64, i64)]) -> i64 {
    let nu = n as usize;
    let mut adj: Vec<Vec<i64>> = vec![Vec::new(); nu];
    for &(u, v) in edges {
        adj[u as usize].push(v);
        adj[v as usize].push(u);
    }
    let mut best = n + 1;
    for start in 0..nu {
        let mut dist = vec![-1i64; nu];
        let mut parent = vec![-1i64; nu];
        let mut queue: VecDeque<i64> = VecDeque::new();
        dist[start] = 0;
        queue.push_back(start as i64);
        while let Some(u) = queue.pop_front() {
            let u = u as usize;
            for &v in &adj[u] {
                let vu = v as usize;
                if dist[vu] < 0 {
                    dist[vu] = dist[u] + 1;
                    parent[vu] = u as i64;
                    queue.push_back(v);
                } else if v != parent[u] {
                    best = best.min(dist[u] + dist[vu] + 1);
                }
            }
        }
    }
    if best > n { -1 } else { best }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fresh_edge(n: i64, has: &mut [bool], seed: &mut i64) -> (i64, i64) {
    loop {
        let u = next_random(seed) % n;
        let v = next_random(seed) % n;
        if u != v && !has[(u * n + v) as usize] {
            has[(u * n + v) as usize] = true;
            has[(v * n + u) as usize] = true;
            return (u, v);
        }
    }
}

fn main() {
    let n: i64 = 1000;
    let mut seed: i64 = 2608;
    let mut has = vec![false; (n * n) as usize];
    let mut edges: Vec<(i64, i64)> = (0..1000).map(|_| fresh_edge(n, &mut has, &mut seed)).collect();
    let mut check: i64 = 0;
    for pass in 0..20 {
        for _ in 0..5 {
            let i = (next_random(&mut seed) % 1000) as usize;
            let (u, v) = edges[i];
            has[(u * n + v) as usize] = false;
            has[(v * n + u) as usize] = false;
            edges[i] = fresh_edge(n, &mut has, &mut seed);
        }
        check = (check * 31 + find_shortest_cycle(n, &edges) + 1 + pass) % 1000000007;
    }
    println!("20 passes over 1000 vertices and 1000 edges: checksum {}", check);
}
