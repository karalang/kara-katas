// LeetCode #2603 bench -- Rust: 20 random trees from the LCG, 1..32768
// vertices each (vertex i hangs off a uniform earlier
// vertex, then a coin with probability 1/8), the star
// leaf-pruning arm on each, n and the answer folded
// into the checksum.

use std::collections::VecDeque;

fn collect_coins(coins: &[i64], edges: &[(i64, i64)]) -> i64 {
    let n = coins.len();
    if n <= 1 {
        return 0;
    }
    let mut adj: Vec<Vec<i64>> = vec![Vec::new(); n];
    for &(u, v) in edges {
        adj[u as usize].push(v);
        adj[v as usize].push(u);
    }
    let mut degree: Vec<i64> =
        adj.iter().map(|a| a.len() as i64).collect();
    let mut removed = vec![false; n];
    let mut queue: VecDeque<i64> = VecDeque::new();
    for u in 0..n {
        if degree[u] == 1 && coins[u] == 0 {
            queue.push_back(u as i64);
        }
    }
    while let Some(u) = queue.pop_front() {
        let u = u as usize;
        if removed[u] || coins[u] == 1 || degree[u] != 1 {
            continue;
        }
        removed[u] = true;
        for &v in &adj[u] {
            let v = v as usize;
            if !removed[v] {
                degree[v] -= 1;
                if degree[v] == 1 && coins[v] == 0 {
                    queue.push_back(v as i64);
                }
            }
        }
    }
    for _ in 0..2 {
        let leaves: Vec<usize> = (0..n)
            .filter(|&u| !removed[u] && degree[u] == 1)
            .collect();
        for &u in &leaves {
            removed[u] = true;
        }
        for &u in &leaves {
            for &v in &adj[u] {
                let v = v as usize;
                if !removed[v] {
                    degree[v] -= 1;
                }
            }
        }
    }
    let kept = edges
        .iter()
        .filter(|&&(u, v)| {
            !removed[u as usize] && !removed[v as usize]
        })
        .count() as i64;
    2 * kept
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn main() {
    let mut seed: i64 = 2603;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let n = 1 + next_random(&mut seed) % 32768;
        let mut edges: Vec<(i64, i64)> = Vec::new();
        for i in 1..n {
            edges.push((next_random(&mut seed) % i, i));
        }
        let mut coins: Vec<i64> = Vec::new();
        for _ in 0..n {
            coins.push(
                if next_random(&mut seed) % 8 == 0 { 1 }
                else { 0 });
        }
        check = fold(check, n);
        check = fold(check, collect_coins(&coins, &edges));
    }
    println!("20 random trees: checksum {}", check);
}
