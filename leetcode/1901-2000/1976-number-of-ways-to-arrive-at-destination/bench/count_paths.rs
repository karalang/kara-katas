// LeetCode #1976 bench: ten road maps of 200 intersections and 4000 roads
// of times from 1 to 3 drawn once; then 2000 calls of the ★ arm, each on
// the map the checksum so far picks.
use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashSet};

const MOD: i64 = 1000000007;

fn count_paths(n: usize, roads: &[Vec<i64>]) -> i64 {
    // Dijkstra from 0 over a smallest-first heap of (time, node); each
    // node's ways are the sum of the ways of the nodes it is reached from at
    // its shortest time, settled before it, as a road has a positive time
    let mut adj: Vec<Vec<(usize, i64)>> = vec![Vec::new(); n];
    for r in roads {
        adj[r[0] as usize].push((r[1] as usize, r[2]));
        adj[r[1] as usize].push((r[0] as usize, r[2]));
    }
    let mut dist = vec![i64::MAX; n];
    let mut ways = vec![0i64; n];
    dist[0] = 0;
    ways[0] = 1;
    let mut queue = BinaryHeap::new();
    queue.push(Reverse((0i64, 0usize)));
    while let Some(Reverse((d, u))) = queue.pop() {
        if d > dist[u] {
            continue;
        }
        for &(v, t) in &adj[u] {
            let reach = d + t;
            if reach < dist[v] {
                dist[v] = reach;
                ways[v] = ways[u];
                queue.push(Reverse((reach, v)));
            } else if reach == dist[v] {
                ways[v] = (ways[v] + ways[u]) % MOD;
            }
        }
    }
    ways[n - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

// a connected road map: each node from 1 up joined to a random one before
// it, then `extra` more roads between pairs not yet joined
fn random_roads(seed: &mut i64, n: i64, extra: i64, most: i64) -> Vec<Vec<i64>> {
    let mut seen: HashSet<i64> = HashSet::new();
    let mut roads = Vec::new();
    for v in 1..n {
        let u = next_random(seed) % v;
        seen.insert(u * n + v);
        roads.push(vec![v, u, 1 + next_random(seed) % most]);
    }
    let mut left = extra;
    while left > 0 {
        let a = next_random(seed) % n;
        let b = next_random(seed) % n;
        if a != b && seen.insert(a.min(b) * n + a.max(b)) {
            roads.push(vec![a, b, 1 + next_random(seed) % most]);
            left -= 1;
        }
    }
    roads
}

fn main() {
    let mut seed = 1976;
    let maps: Vec<Vec<Vec<i64>>> = (0..10).map(|_| random_roads(&mut seed, 200, 3801, 3)).collect();
    let mut check: i64 = 0;
    for _ in 0..2000 {
        check = (check * 31 + count_paths(200, &maps[(check % 10) as usize])) % MOD;
    }
    println!("2000 calls: checksum {}", check);
}
