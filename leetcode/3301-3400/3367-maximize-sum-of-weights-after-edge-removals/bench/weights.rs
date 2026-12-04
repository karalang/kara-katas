// LeetCode #3367 -- the bench in Rust, the ★ arm: the tree rooted at 0 and
// walked in an order from a stack; then in reverse, each node's two bests
// from its children's gains, sorted, the largest above 0 taken.

fn maximize_sum_of_weights(edges: &Vec<Vec<i64>>, k: usize) -> i64 {
    let n = edges.len() + 1;
    let mut near: Vec<Vec<(usize, i64)>> = vec![Vec::new(); n];
    for e in edges.iter() {
        near[e[0] as usize].push((e[1] as usize, e[2]));
        near[e[1] as usize].push((e[0] as usize, e[2]));
    }
    let mut parent: Vec<i64> = vec![-1; n];
    let mut up: Vec<i64> = vec![0; n];
    let mut seen: Vec<bool> = vec![false; n];
    seen[0] = true;
    let mut order: Vec<usize> = Vec::new();
    let mut stack: Vec<usize> = vec![0];
    while let Some(u) = stack.pop() {
        order.push(u);
        for &(v, w) in near[u].iter() {
            if !seen[v] {
                seen[v] = true;
                parent[v] = u as i64;
                up[v] = w;
                stack.push(v);
            }
        }
    }
    let mut free: Vec<i64> = vec![0; n];
    let mut held: Vec<i64> = vec![0; n];
    let mut base: Vec<i64> = vec![0; n];
    let mut gains: Vec<Vec<i64>> = vec![Vec::new(); n];
    for &u in order.iter().rev() {
        let mut g = gains[u].clone();
        g.sort_by(|a, b| b.cmp(a));
        free[u] = base[u] + g.iter().take(k).filter(|&&x| x > 0).sum::<i64>();
        held[u] = base[u] + g.iter().take(k - 1).filter(|&&x| x > 0).sum::<i64>();
        let p = parent[u];
        if p >= 0 {
            let p = p as usize;
            base[p] += free[u];
            gains[p].push(up[u] + held[u] - free[u]);
        }
    }
    free[0]
}

// ---- the bench ---------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // a random tree of 10^5 nodes, the constraints' most, weights up to
    // 10^6, drawn once; then 10 rounds, the r-th setting one edge's
    // weight and answering with k = 1 + r % 5
    let mut seed: i64 = 3367;
    let n: i64 = 100000;
    let mut edges: Vec<Vec<i64>> = (1..n)
        .map(|i| {
            let p = next_random(&mut seed) % i;
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            vec![p, i, 1 + (hi * 32768 + lo) % 1000000]
        })
        .collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..10i64 {
        edges[(r * 7919 % (n - 1)) as usize][2] = 1 + r * 104729 % 1000000;
        let got = maximize_sum_of_weights(&edges, (1 + r % 5) as usize);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("10 rounds over 100000 nodes: sum {}, checksum {}", total, check);
}
