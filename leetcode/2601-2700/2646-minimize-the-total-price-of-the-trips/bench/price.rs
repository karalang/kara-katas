// LeetCode #2646: Minimize the Total Price of the Trips -- the ★ arm in
// Rust, benched: each trip's path counted by a depth-first search that
// reports whether it reached the end, the cheapest cost of every subtree
// with its root at full price or halved, and the same workload as
// price.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn walk(adj: &[Vec<usize>], v: usize, parent: usize, end: usize, count: &mut Vec<i64>) -> bool {
    if v == end {
        count[v] += 1;
        return true;
    }
    for &u in &adj[v] {
        if u != parent && walk(adj, u, v, end, count) {
            count[v] += 1;
            return true;
        }
    }
    false
}

fn cheapest(adj: &[Vec<usize>], v: usize, parent: usize, cost: &[i64]) -> (i64, i64) {
    let mut full = cost[v];
    let mut half = cost[v] / 2;
    for &u in &adj[v] {
        if u != parent {
            let (f, h) = cheapest(adj, u, v, cost);
            full += f.min(h);
            half += f;
        }
    }
    (full, half)
}

fn minimum_total_price(n: usize, edges: &[[usize; 2]], price: &[i64], trips: &[[usize; 2]]) -> i64 {
    let mut adj: Vec<Vec<usize>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0]].push(e[1]);
        adj[e[1]].push(e[0]);
    }
    let mut count = vec![0i64; n];
    for t in trips {
        walk(&adj, t[0], usize::MAX, t[1], &mut count);
    }
    let cost: Vec<i64> = (0..n).map(|v| count[v] * price[v]).collect();
    let (full, half) = cheapest(&adj, 0, usize::MAX, &cost);
    full.min(half)
}

fn main() {
    let n = 5000usize;
    let mut seed = 2646i64;
    let mut edges: Vec<[usize; 2]> = Vec::new();
    for v in 1..n {
        let hi = next_random(&mut seed);
        edges.push([((hi * 32768 + next_random(&mut seed)) % v as i64) as usize, v]);
    }
    let mut price: Vec<i64> = (0..n).map(|_| 2 * (next_random(&mut seed) % 500 + 1)).collect();
    let mut check: i64 = 0;
    for pass in 0..200i64 {
        for _ in 0..10 {
            let v = (next_random(&mut seed) % n as i64) as usize;
            price[v] = 2 * (next_random(&mut seed) % 500 + 1);
        }
        let mut trips: Vec<[usize; 2]> = Vec::new();
        for _ in 0..100 {
            let a = (next_random(&mut seed) % n as i64) as usize;
            let b = (next_random(&mut seed) % n as i64) as usize;
            trips.push([a, b]);
        }
        check = (check * 1009 + minimum_total_price(n, &edges, &price, &trips) + pass) % 1000000007;
    }
    println!("200 passes over a tree of 5000 nodes: checksum {}", check);
}
