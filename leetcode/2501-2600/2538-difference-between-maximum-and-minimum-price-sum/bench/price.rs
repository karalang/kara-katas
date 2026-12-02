// LeetCode #2538 bench, Rust: the ★ arm (one pass up a breadth-first
// order, each node's dearest path down with and without the far end)
// over 20 random trees of 100000 nodes, 10 passes.

fn max_output(n: usize, edges: &[[i64; 2]], price: &[i64]) -> i64 {
    let mut adj: Vec<Vec<i64>> = vec![Vec::new(); n];
    for &[a, b] in edges {
        adj[a as usize].push(b);
        adj[b as usize].push(a);
    }
    let mut order = vec![0i64];
    let mut parent = vec![-1i64; n];
    let mut i = 0;
    while i < order.len() {
        let v = order[i] as usize;
        for &c in &adj[v] {
            if c != parent[v] {
                parent[c as usize] = v as i64;
                order.push(c);
            }
        }
        i += 1;
    }
    let mut with_end = vec![0i64; n];
    let mut without_end = vec![0i64; n];
    let mut best = 0;
    for &v in order.iter().rev() {
        let v = v as usize;
        let mut with_v = price[v];
        let mut without_v = 0;
        for &c in &adj[v] {
            if c == parent[v] {
                continue;
            }
            let c = c as usize;
            best = best.max(with_v + without_end[c]).max(without_v + with_end[c]);
            with_v = with_v.max(with_end[c] + price[v]);
            without_v = without_v.max(without_end[c] + price[v]);
        }
        with_end[v] = with_v;
        without_end[v] = without_v;
    }
    best
}

fn main() {
    let mut seed: i64 = 2538;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut cases: Vec<(Vec<[i64; 2]>, Vec<i64>)> = Vec::new();
    for _ in 0..20 {
        let mut edges = Vec::new();
        for i in 1..100000i64 {
            let a = next_random();
            let p = (a * 32768 + next_random()) % i;
            if next_random() % 2 == 0 {
                edges.push([p, i]);
            } else {
                edges.push([i, p]);
            }
        }
        let price: Vec<i64> = (0..100000)
            .map(|_| {
                let a = next_random();
                (a * 32768 + next_random()) % 100000 + 1
            })
            .collect();
        cases.push((edges, price));
    }
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = (check % 20) as usize;
        for i in 0..20 {
            let (edges, price) = &cases[(start + i) % 20];
            check = (check * 131 + max_output(100000, edges, price) + pass) % 1000000007;
        }
    }
    println!("10 passes over 20 trees of 100000 nodes: checksum {}", check);
}
