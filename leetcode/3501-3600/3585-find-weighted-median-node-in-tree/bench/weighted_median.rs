// Bench for LeetCode #3585: the star arm on 5 cases of
// n = 20000 nodes with 20000 queries each,
// generated in the loop from the LCG (seed
// 3585, continuing across cases): node i > 0
// attaches to a uniform earlier node with
// weight uniform in 1..1000000 (a random
// recursive tree, expected depth O(log n)),
// and query endpoints are uniform. Generation
// is inside the timed region for every
// implementation. The sink folds every answer
// as check = (check * 131 + (got + 1) %
// 1000000007) % 1000000007 and prints
// "5 cases: checksum N".

fn weighted_median(
    n: i64,
    edges: &[[i64; 3]],
    queries: &[[i64; 2]],
) -> Vec<i64> {
    let n = n as usize;
    let mut adj: Vec<Vec<(i64, i64)>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0] as usize].push((e[1], e[2]));
        adj[e[1] as usize].push((e[0], e[2]));
    }
    let mut depth = vec![-1i64; n];
    let mut dist = vec![0i64; n];
    let mut up = vec![[-1i64; 17]; n];
    depth[0] = 0;
    let mut stack = vec![0i64];
    while let Some(cur) = stack.pop() {
        for &(nb, w) in &adj[cur as usize] {
            if depth[nb as usize] == -1 {
                depth[nb as usize] = depth[cur as usize] + 1;
                dist[nb as usize] = dist[cur as usize] + w;
                up[nb as usize][0] = cur;
                stack.push(nb);
            }
        }
    }
    for k in 1..17 {
        for v in 0..n {
            let mid = up[v][k - 1];
            if mid != -1 {
                up[v][k] = up[mid as usize][k - 1];
            }
        }
    }
    let lca = |a0: i64, b0: i64| -> i64 {
        let (mut a, mut b) = (a0, b0);
        if depth[a as usize] < depth[b as usize] {
            std::mem::swap(&mut a, &mut b);
        }
        let mut diff = depth[a as usize] - depth[b as usize];
        let mut k = 0;
        while diff > 0 {
            if diff % 2 == 1 {
                a = up[a as usize][k];
            }
            diff /= 2;
            k += 1;
        }
        if a == b {
            return a;
        }
        for j in (0..17).rev() {
            if up[a as usize][j] != -1
                && up[a as usize][j] != up[b as usize][j]
            {
                a = up[a as usize][j];
                b = up[b as usize][j];
            }
        }
        up[a as usize][0]
    };
    let mut ans = Vec::new();
    for q in queries {
        let (u, v) = (q[0], q[1]);
        if u == v {
            ans.push(u);
            continue;
        }
        let w = lca(u, v);
        let total =
            dist[u as usize] + dist[v as usize] - 2 * dist[w as usize];
        let need = (total + 1) / 2;
        let up_len = dist[u as usize] - dist[w as usize];
        if need <= up_len {
            let mut cur = u;
            for j in (0..17).rev() {
                let anc = up[cur as usize][j];
                if anc != -1
                    && dist[u as usize] - dist[anc as usize] < need
                {
                    cur = anc;
                }
            }
            ans.push(up[cur as usize][0]);
        } else {
            let target = dist[w as usize] + (need - up_len);
            let mut cur = v;
            for j in (0..17).rev() {
                let anc = up[cur as usize][j];
                if anc != -1
                    && depth[anc as usize] >= depth[w as usize]
                    && dist[anc as usize] >= target
                {
                    cur = anc;
                }
            }
            ans.push(cur);
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3585;
    let mut check: i64 = 0;
    for _case in 0..5 {
        let mut edges: Vec<[i64; 3]> = Vec::new();
        for i in 1..20000i64 {
            let p = next_random(&mut seed) % i;
            let w = 1 + next_random(&mut seed) % 1000000;
            edges.push([p, i, w]);
        }
        let mut queries: Vec<[i64; 2]> = Vec::new();
        for _i in 0..20000 {
            let u = next_random(&mut seed) % 20000;
            let v = next_random(&mut seed) % 20000;
            queries.push([u, v]);
        }
        let got = weighted_median(20000, &edges, &queries);
        for a in got {
            check = (check * 131 + (a + 1) % 1000000007) % 1000000007;
        }
    }
    println!("5 cases: checksum {}", check);
}
