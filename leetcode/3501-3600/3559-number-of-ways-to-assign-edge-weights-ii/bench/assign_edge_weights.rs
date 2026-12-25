// LeetCode #3559 bench -- Rust: the
// star arm (binary-lifting LCA plus
// precomputed powers of two) on 10
// recursive trees of n = 20000 nodes
// with 20000 queries each, generated
// in the loop from the LCG (seed
// 3559): node i attaches to a drawn
// earlier node, then each query draws
// two nodes. Generation is inside the
// timed region. The checksum folds in
// every answer as check = (check * 131
// + got + 1) % 1000000007.

fn lca(
    up: &[Vec<i64>],
    depth: &[i64],
    a: i64,
    b: i64,
) -> i64 {
    let mut a = a;
    let mut b = b;
    if depth[a as usize] < depth[b as usize] {
        std::mem::swap(&mut a, &mut b);
    }
    let mut diff =
        depth[a as usize] - depth[b as usize];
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
    for k in (0..up.len()).rev() {
        if up[k][a as usize] != up[k][b as usize] {
            a = up[k][a as usize];
            b = up[k][b as usize];
        }
    }
    up[0][a as usize]
}

fn assign_edge_weights(
    edges: &[(i64, i64)],
    queries: &[(i64, i64)],
) -> Vec<i64> {
    let n = edges.len() + 1;
    let mut adj: Vec<Vec<i64>> =
        vec![Vec::new(); n + 1];
    for &(a, b) in edges {
        adj[a as usize].push(b);
        adj[b as usize].push(a);
    }
    let levels = 17;
    let mut up: Vec<Vec<i64>> =
        vec![vec![1; n + 1]; levels];
    let mut depth = vec![0i64; n + 1];
    let mut seen = vec![false; n + 1];
    seen[1] = true;
    let mut stack: Vec<i64> = vec![1];
    while let Some(u) = stack.pop() {
        for &v in &adj[u as usize] {
            if !seen[v as usize] {
                seen[v as usize] = true;
                depth[v as usize] =
                    depth[u as usize] + 1;
                up[0][v as usize] = u;
                stack.push(v);
            }
        }
    }
    for k in 1..levels {
        for v in 1..=n {
            up[k][v] =
                up[k - 1][up[k - 1][v] as usize];
        }
    }
    let mut pow2 = vec![1i64; n + 1];
    for i in 1..=n {
        pow2[i] = pow2[i - 1] * 2 % 1000000007;
    }
    let mut ans: Vec<i64> = Vec::new();
    for &(u, v) in queries {
        let w = lca(&up, &depth, u, v);
        let dist = depth[u as usize]
            + depth[v as usize]
            - 2 * depth[w as usize];
        if dist == 0 {
            ans.push(0);
        } else {
            ans.push(pow2[(dist - 1) as usize]);
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 20000;
    let mut seed: i64 = 3559;
    let mut check: i64 = 0;
    for _case in 0..10 {
        let mut edges: Vec<(i64, i64)> = Vec::new();
        for i in 2..=n {
            let p = 1 + next_random(&mut seed)
                % (i - 1);
            edges.push((p, i));
        }
        let mut queries: Vec<(i64, i64)> =
            Vec::new();
        for _q in 0..20000 {
            let a = 1 + next_random(&mut seed) % n;
            let b = 1 + next_random(&mut seed) % n;
            queries.push((a, b));
        }
        let got = assign_edge_weights(
            &edges, &queries);
        for v in got {
            check = (check * 131 + v + 1)
                % 1000000007;
        }
    }
    println!("10 cases: checksum {}", check);
}
