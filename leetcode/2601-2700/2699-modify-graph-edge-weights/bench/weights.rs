// LeetCode #2699: Modify Graph Edge Weights -- the ★ arm in Rust, benched:
// every -1 edge first at 2 * 10^9, then set to 1 one at a time until the
// shortest path reaches the target, the same workload as weights.kara.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

const BIG: i64 = 2000000000;

fn shortest(n: usize, edges: &[Vec<i64>], source: usize, destination: usize) -> i64 {
    let mut adj: Vec<Vec<(usize, i64)>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0] as usize].push((e[1] as usize, e[2]));
        adj[e[1] as usize].push((e[0] as usize, e[2]));
    }
    let mut dist = vec![BIG * 1000; n];
    dist[source] = 0;
    let mut heap = BinaryHeap::new();
    heap.push(Reverse((0i64, source)));
    while let Some(Reverse((d, v))) = heap.pop() {
        if d > dist[v] {
            continue;
        }
        for &(u, w) in &adj[v] {
            if d + w < dist[u] {
                dist[u] = d + w;
                heap.push(Reverse((d + w, u)));
            }
        }
    }
    dist[destination]
}

fn modified_graph_edges(n: usize, edges: &[Vec<i64>], source: usize, destination: usize, target: i64) -> Vec<Vec<i64>> {
    let mut out: Vec<Vec<i64>> = edges.iter().map(|e| vec![e[0], e[1], if e[2] == -1 { BIG } else { e[2] }]).collect();
    let d = shortest(n, &out, source, destination);
    if d < target {
        return Vec::new();
    }
    if d == target {
        return out;
    }
    for k in 0..edges.len() {
        if edges[k][2] != -1 {
            continue;
        }
        out[k][2] = 1;
        let d = shortest(n, &out, source, destination);
        if d <= target {
            out[k][2] += target - d;
            return out;
        }
    }
    Vec::new()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % n
}

fn main() {
    let n: i64 = 150;
    let mut seed = 2699i64;
    let mut used = vec![false; (n * n) as usize];
    let mut edges: Vec<Vec<i64>> = Vec::new();
    for _ in 0..600 {
        let a = place(&mut seed, n);
        let b = place(&mut seed, n);
        if a == b || used[(a * n + b) as usize] {
            continue;
        }
        used[(a * n + b) as usize] = true;
        used[(b * n + a) as usize] = true;
        let w = if place(&mut seed, 6) == 0 { -1 } else { 1 + place(&mut seed, 1000) };
        edges.push(vec![a, b, w]);
    }
    let mut check: i64 = 0;
    for p in 0..1000i64 {
        let source = place(&mut seed, n);
        let destination = (source + 1 + place(&mut seed, n - 1)) % n;
        let target = 1 + place(&mut seed, 800);
        let out = modified_graph_edges(n as usize, &edges, source as usize, destination as usize, target);
        let mut s = out.len() as i64;
        for e in &out {
            s += e[2];
        }
        check = (check * 1009 + s % 1000000007 + p) % 1000000007;
    }
    println!("1000 passes over {} edges: checksum {}", edges.len(), check);
}
