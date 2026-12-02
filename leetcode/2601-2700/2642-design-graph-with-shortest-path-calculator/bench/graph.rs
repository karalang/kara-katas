// LeetCode #2642: Design Graph With Shortest Path Calculator -- the ★ arm
// in Rust, benched: lists of outgoing edges, each question answered by
// Dijkstra's search with a `BinaryHeap` of `Reverse` entries, and the
// same workload as graph.kara.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

struct Graph {
    out: Vec<Vec<(usize, i64)>>,
}

impl Graph {
    fn new(n: usize, edges: &[[i64; 3]]) -> Graph {
        let mut graph = Graph { out: vec![Vec::new(); n] };
        for e in edges {
            graph.add_edge(e);
        }
        graph
    }

    fn add_edge(&mut self, edge: &[i64; 3]) {
        self.out[edge[0] as usize].push((edge[1] as usize, edge[2]));
    }

    fn shortest_path(&self, from: usize, to: usize) -> i64 {
        let mut dist = vec![-1i64; self.out.len()];
        let mut queue = BinaryHeap::new();
        queue.push(Reverse((0i64, from)));
        while let Some(Reverse((d, u))) = queue.pop() {
            if dist[u] >= 0 {
                continue;
            }
            dist[u] = d;
            if u == to {
                return d;
            }
            for &(v, cost) in &self.out[u] {
                if dist[v] < 0 {
                    queue.push(Reverse((d + cost, v)));
                }
            }
        }
        -1
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let n = 100i64;
    let mut seed = 2642i64;
    let mut free: Vec<(i64, i64)> = Vec::new();
    for u in 0..n {
        for v in 0..n {
            if u != v {
                free.push((u, v));
            }
        }
    }
    let mut edges: Vec<[i64; 3]> = Vec::new();
    for _ in 0..1000 {
        let i = (wide(&mut seed) % free.len() as i64) as usize;
        let (u, v) = free.swap_remove(i);
        edges.push([u, v, wide(&mut seed) % 1000000 + 1]);
    }
    let mut graph = Graph::new(n as usize, &edges);
    let mut check = 0i64;
    for q in 0..60000i64 {
        if q % 100 == 0 {
            let i = (wide(&mut seed) % free.len() as i64) as usize;
            let (u, v) = free.swap_remove(i);
            graph.add_edge(&[u, v, wide(&mut seed) % 1000000 + 1]);
        }
        let a = next_random(&mut seed) % n;
        let b = next_random(&mut seed) % n;
        check = (check * 31 + graph.shortest_path(a as usize, b as usize) + 1 + q) % 1000000007;
    }
    println!("60000 questions over 100 nodes: checksum {}", check);
}
