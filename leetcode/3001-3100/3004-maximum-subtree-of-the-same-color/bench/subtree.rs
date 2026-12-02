// LeetCode #3004: Maximum Subtree of the Same Color -- the bench twin of
// subtree.kara: an explicit stack orders every node before its
// children, and the order walked back settles each node's size and
// whether its subtree is one color.

fn maximum_subtree_size(edges: &[Vec<i64>], colors: &[i64]) -> i64 {
    let n = colors.len();
    let mut adj: Vec<Vec<i64>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0] as usize].push(e[1]);
        adj[e[1] as usize].push(e[0]);
    }
    let mut parent: Vec<i64> = vec![-1; n];
    let mut order: Vec<i64> = Vec::new();
    let mut stack: Vec<i64> = vec![0];
    let mut seen = vec![false; n];
    seen[0] = true;
    while let Some(v) = stack.pop() {
        order.push(v);
        for &u in &adj[v as usize] {
            if !seen[u as usize] {
                seen[u as usize] = true;
                parent[u as usize] = v;
                stack.push(u);
            }
        }
    }
    let mut size: Vec<i64> = vec![1; n];
    let mut uniform = vec![true; n];
    let mut best = 0;
    for &v in order.iter().rev() {
        let v = v as usize;
        if uniform[v] {
            best = best.max(size[v]);
        }
        let p = parent[v];
        if p >= 0 {
            let p = p as usize;
            size[p] += size[v];
            if !uniform[v] || colors[v] != colors[p] {
                uniform[p] = false;
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (20i64, 50000i64, 10i64);
    let mut seed = 3004;
    let mut trees: Vec<(Vec<Vec<i64>>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let mut edges: Vec<Vec<i64>> = Vec::new();
        for i in 1..n {
            let p = next_random(&mut seed) % i;
            edges.push(vec![p, i]);
        }
        for i in (1..edges.len()).rev() {
            let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
            edges.swap(i, j);
        }
        let palette = 1 + next_random(&mut seed) % 3;
        let colors: Vec<i64> = (0..n).map(|_| 1 + next_random(&mut seed) % palette).collect();
        trees.push((edges, colors));
    }
    let mut check = 0;
    for round in 0..rounds {
        for (edges, colors) in &trees {
            check = (check * 31 + maximum_subtree_size(edges, colors) + round) % 1000000007;
        }
    }
    println!("{} trees of {} nodes, {} rounds: checksum {}", count, n, rounds, check);
}
