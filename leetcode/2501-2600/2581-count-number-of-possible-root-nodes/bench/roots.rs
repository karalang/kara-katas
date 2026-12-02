// LeetCode #2581: Count Number of Possible Root Nodes -- the ★ arm in
// Rust, benched: the same rerooting and the same workload as roots.kara.

use std::collections::HashSet;

fn root_count(edges: &[(i64, i64)], guesses: &[(i64, i64)], k: i64) -> i64 {
    let n = edges.len() + 1;
    let mut adj: Vec<Vec<i64>> = vec![Vec::new(); n];
    for &(a, b) in edges {
        adj[a as usize].push(b);
        adj[b as usize].push(a);
    }
    let guessed: HashSet<(i64, i64)> = guesses.iter().cloned().collect();
    let mut parent: Vec<i64> = vec![-1; n];
    let mut order: Vec<i64> = vec![0];
    let mut i = 0;
    while i < order.len() {
        let u = order[i] as usize;
        for &v in &adj[u] {
            if v != parent[u] {
                parent[v as usize] = u as i64;
                order.push(v);
            }
        }
        i += 1;
    }
    let mut right: Vec<i64> = vec![0; n];
    for &v in order.iter().skip(1) {
        if guessed.contains(&(parent[v as usize], v)) {
            right[0] += 1;
        }
    }
    let mut roots = 0;
    for &u in &order {
        if u != 0 {
            let p = parent[u as usize];
            right[u as usize] = right[p as usize];
            if guessed.contains(&(p, u)) {
                right[u as usize] -= 1;
            }
            if guessed.contains(&(u, p)) {
                right[u as usize] += 1;
            }
        }
        if right[u as usize] >= k {
            roots += 1;
        }
    }
    roots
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
    let mut seed = 2581;
    let mut trees: Vec<Vec<(i64, i64)>> = Vec::new();
    let mut picks: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4 {
        let mut edges = Vec::new();
        let mut pick = Vec::new();
        for v in 1..50000i64 {
            edges.push((wide(&mut seed) % v, v));
            pick.push(next_random(&mut seed) % 4);
        }
        trees.push(edges);
        picks.push(pick);
    }
    let count = trees.len();
    let mut check: i64 = 0;
    for pass in 0..10i64 {
        for t in 0..count {
            let at = (wide(&mut seed) % 49999) as usize;
            picks[t][at] = next_random(&mut seed) % 4;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            let t = (start + i) % count;
            let mut guesses: Vec<(i64, i64)> = Vec::new();
            let mut down = 0;
            for e in 0..trees[t].len() {
                let (a, b) = trees[t][e];
                let p = picks[t][e];
                if p == 1 || p == 3 {
                    guesses.push((a, b));
                    down += 1;
                }
                if p == 2 || p == 3 {
                    guesses.push((b, a));
                }
            }
            let k = down + next_random(&mut seed) % 21 - 10;
            check = (check * 31 + root_count(&trees[t], &guesses, k) + pass) % 1000000007;
        }
    }
    println!("10 passes over 4 trees of 50000 nodes: checksum {}", check);
}
