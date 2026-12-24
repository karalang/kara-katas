// LeetCode #3515 bench -- Rust: the star
// arm (Euler tour plus a Fenwick tree:
// subtree range-add of each update's delta,
// point query at tin[x] added to the
// initial root distance) on 30 random cases
// of n = 10000, q = 10000 from the LCG
// (seed 3515): a random recursive tree with
// weights in 1..=10000, then queries drawn
// half updates of a uniform edge, half
// distance queries. Generation is inside
// the timed region. The checksum folds in
// every answer.

fn fenwick_add(bit: &mut [i64], n: i64, idx: i64, delta: i64) {
    let mut i = idx;
    while i <= n + 1 {
        bit[i as usize] += delta;
        i += i & -i;
    }
}

fn fenwick_sum(bit: &[i64], idx: i64) -> i64 {
    let mut total: i64 = 0;
    let mut i = idx;
    while i > 0 {
        total += bit[i as usize];
        i -= i & -i;
    }
    total
}

fn tree_queries(
    n: i64,
    edges: &[Vec<i64>],
    queries: &[Vec<i64>],
) -> Vec<i64> {
    if n == 0 {
        return Vec::new();
    }
    let mut adj: Vec<Vec<(i64, i64)>> =
        vec![Vec::new(); (n + 1) as usize];
    for e in edges {
        adj[e[0] as usize].push((e[1], e[2]));
        adj[e[1] as usize].push((e[0], e[2]));
    }
    let mut parent = vec![0i64; (n + 1) as usize];
    let mut edge_w = vec![0i64; (n + 1) as usize];
    let mut dist = vec![0i64; (n + 1) as usize];
    let mut tin = vec![0i64; (n + 1) as usize];
    let mut tout = vec![0i64; (n + 1) as usize];
    let mut timer: i64 = 1;
    // (node, parent, root distance, is-exit)
    let mut stack: Vec<(i64, i64, i64, bool)> =
        vec![(1, 0, 0, false)];
    while let Some((u, p, d, exit)) = stack.pop() {
        if exit {
            tout[u as usize] = timer - 1;
        } else {
            tin[u as usize] = timer;
            timer += 1;
            dist[u as usize] = d;
            stack.push((u, p, d, true));
            for &(v, w) in &adj[u as usize] {
                if v != p {
                    parent[v as usize] = u;
                    edge_w[v as usize] = w;
                    stack.push((v, u, d + w, false));
                }
            }
        }
    }
    let mut bit = vec![0i64; (n + 3) as usize];
    let mut ans: Vec<i64> = Vec::new();
    for q in queries {
        if q[0] == 1 {
            let child = if parent[q[1] as usize] == q[2] {
                q[1]
            } else {
                q[2]
            };
            let delta = q[3] - edge_w[child as usize];
            edge_w[child as usize] = q[3];
            fenwick_add(&mut bit, n, tin[child as usize], delta);
            fenwick_add(
                &mut bit,
                n,
                tout[child as usize] + 1,
                -delta,
            );
        } else {
            ans.push(
                dist[q[1] as usize]
                    + fenwick_sum(&bit, tin[q[1] as usize]),
            );
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_case(
    seed: &mut i64,
    n: i64,
    q: i64,
    wmax: i64,
) -> (Vec<Vec<i64>>, Vec<Vec<i64>>) {
    let mut edges: Vec<Vec<i64>> = Vec::new();
    for node in 2..n + 1 {
        let parent = 1 + next_random(seed) % (node - 1);
        let w = 1 + next_random(seed) % wmax;
        edges.push(vec![parent, node, w]);
    }
    let mut queries: Vec<Vec<i64>> = Vec::new();
    for _ in 0..q {
        let t = next_random(seed) % 2;
        if t == 0 && n > 1 {
            let e = &edges[(next_random(seed) % (n - 1)) as usize];
            let (u, v) = (e[0], e[1]);
            let flip = next_random(seed) % 2;
            let w = 1 + next_random(seed) % wmax;
            if flip == 0 {
                queries.push(vec![1, u, v, w]);
            } else {
                queries.push(vec![1, v, u, w]);
            }
        } else {
            queries.push(vec![2, 1 + next_random(seed) % n]);
        }
    }
    (edges, queries)
}

fn main() {
    let mut seed: i64 = 3515;
    let mut check: i64 = 0;
    for _case in 0..30 {
        let (edges, queries) =
            random_case(&mut seed, 10000, 10000, 10000);
        for x in tree_queries(10000, &edges, &queries) {
            check = (check * 131 + x % 1000000007) % 1000000007;
        }
    }
    println!("30 random cases: checksum {}", check);
}
