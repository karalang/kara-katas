// LeetCode #3553 bench -- Rust: the
// star arm (binary-lifting LCA plus
// root distances, answer half the sum
// of the three pairwise distances) on
// 40 recursive trees of n = 10000
// nodes with 10000 queries each,
// generated in the loop from the LCG
// (seed 3553): node i attaches to a
// drawn earlier node with a drawn
// weight (1 + draw % 100000), then
// each query draws three terminals.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got + 1) % 1000000007.

fn lca(up: &Vec<Vec<i64>>, depth: &Vec<i64>,
       a0: i64, b0: i64) -> i64 {
    let mut a = a0;
    let mut b = b0;
    if depth[a as usize] < depth[b as usize] {
        std::mem::swap(&mut a, &mut b);
    }
    let mut diff = depth[a as usize]
        - depth[b as usize];
    let mut k: usize = 0;
    while diff > 0 {
        if diff % 2 == 1 {
            a = up[k][a as usize];
        }
        diff /= 2;
        k += 1;
    }
    if a == b {
        return a;
    }
    let mut k = up.len() - 1;
    loop {
        if up[k][a as usize] != up[k][b as usize] {
            a = up[k][a as usize];
            b = up[k][b as usize];
        }
        if k == 0 {
            break;
        }
        k -= 1;
    }
    up[0][a as usize]
}

fn tree_dist(up: &Vec<Vec<i64>>,
             depth: &Vec<i64>,
             dist: &Vec<i64>,
             a: i64, b: i64) -> i64 {
    let w = lca(up, depth, a, b);
    dist[a as usize] + dist[b as usize]
        - 2 * dist[w as usize]
}

fn minimum_weight(edges: &Vec<[i64; 3]>,
                  queries: &Vec<[i64; 3]>)
        -> Vec<i64> {
    let n = edges.len() + 1;
    let mut adj: Vec<Vec<(i64, i64)>> =
        vec![Vec::new(); n];
    for e in edges.iter() {
        adj[e[0] as usize].push((e[1], e[2]));
        adj[e[1] as usize].push((e[0], e[2]));
    }
    let levels = 17;
    let mut up: Vec<Vec<i64>> =
        vec![vec![0; n]; levels];
    let mut depth = vec![0i64; n];
    let mut dist = vec![0i64; n];
    let mut seen = vec![false; n];
    seen[0] = true;
    let mut stack: Vec<(i64, i64)> = vec![(0, 0)];
    while let Some((u, p)) = stack.pop() {
        up[0][u as usize] = p;
        for e in adj[u as usize].iter() {
            if !seen[e.0 as usize] {
                seen[e.0 as usize] = true;
                depth[e.0 as usize] =
                    depth[u as usize] + 1;
                dist[e.0 as usize] =
                    dist[u as usize] + e.1;
                stack.push((e.0, u));
            }
        }
    }
    for k in 1..levels {
        for v in 0..n {
            up[k][v] =
                up[k - 1][up[k - 1][v] as usize];
        }
    }
    let mut ans: Vec<i64> = Vec::new();
    for q in queries.iter() {
        let total =
            tree_dist(&up, &depth, &dist,
                      q[0], q[1])
            + tree_dist(&up, &depth, &dist,
                        q[1], q[2])
            + tree_dist(&up, &depth, &dist,
                        q[0], q[2]);
        ans.push(total / 2);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 10000;
    let mut seed: i64 = 3553;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut edges: Vec<[i64; 3]> = Vec::new();
        for i in 1..n {
            let p = next_random(&mut seed) % i;
            let w = 1
                + next_random(&mut seed) % 100000;
            edges.push([p, i, w]);
        }
        let mut queries: Vec<[i64; 3]> =
            Vec::new();
        for _q in 0..10000 {
            let a = next_random(&mut seed) % n;
            let b = next_random(&mut seed) % n;
            let c = next_random(&mut seed) % n;
            queries.push([a, b, c]);
        }
        let ans = minimum_weight(&edges, &queries);
        for v in ans.iter() {
            check = (check * 131 + *v + 1)
                % 1000000007;
        }
    }
    println!("40 cases: checksum {}", check);
}
