// LeetCode #3123 bench -- the ★ arm: Dijkstra from node 0 and from node
// n - 1 with a smallest-first heap of (distance, node); an edge is on a
// shortest path when one end's distance, its weight and the other end's
// distance from n - 1 add up to the shortest.

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn distances(n: usize, around: &[Vec<(usize, i64)>], from: usize) -> Vec<i64> {
    let mut dist = vec![i64::MAX; n];
    let mut queue = BinaryHeap::new();
    dist[from] = 0;
    queue.push(Reverse((0i64, from)));
    while let Some(Reverse((d, u))) = queue.pop() {
        if d > dist[u] {
            continue;
        }
        for &(v, w) in &around[u] {
            if d + w < dist[v] {
                dist[v] = d + w;
                queue.push(Reverse((d + w, v)));
            }
        }
    }
    dist
}

fn find_answer(n: usize, edges: &[[i64; 3]]) -> Vec<bool> {
    let mut around: Vec<Vec<(usize, i64)>> = vec![Vec::new(); n];
    for e in edges {
        around[e[0] as usize].push((e[1] as usize, e[2]));
        around[e[1] as usize].push((e[0] as usize, e[2]));
    }
    let start = distances(n, &around, 0);
    let end = distances(n, &around, n - 1);
    let shortest = start[n - 1];
    edges
        .iter()
        .map(|e| {
            let (a, b, w) = (e[0] as usize, e[1] as usize, e[2]);
            let through = |x: usize, y: usize| start[x] != i64::MAX && end[y] != i64::MAX && start[x] + w + end[y] == shortest;
            shortest != i64::MAX && (through(a, b) || through(b, a))
        })
        .collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, m) = (6i64, 30000i64, 150000usize);
    let mut seed = 3123i64;
    let graphs: Vec<Vec<[i64; 3]>> = (0..count)
        .map(|_| {
            let mut edges = Vec::new();
            while edges.len() < m {
                let a = next_random(&mut seed) % n;
                let b = next_random(&mut seed) % n;
                if a != b {
                    edges.push([a, b, 1 + next_random(&mut seed) % 4]);
                }
            }
            edges
        })
        .collect();
    let mut check = 0i64;
    for edges in &graphs {
        let on = find_answer(n as usize, edges);
        for (i, &x) in on.iter().enumerate() {
            if x {
                check = (check * 31 + i as i64 + 1) % 1000000007;
            }
        }
    }
    println!("{count} graphs of {n} nodes and {m} edges: checksum {check}");
}
