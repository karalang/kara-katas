// LeetCode #2920: Maximum Points After Collecting Coins From All Nodes
// -- the bench's Rust mirror (see points.kara).

const LEVELS: usize = 15;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maximum_points(edges: &[Vec<i64>], coins: &[i64], k: i64) -> i64 {
    let n = coins.len();
    let mut adj: Vec<Vec<usize>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0] as usize].push(e[1] as usize);
        adj[e[1] as usize].push(e[0] as usize);
    }
    let mut parent = vec![usize::MAX; n];
    let mut order = vec![0usize];
    let mut i = 0;
    while i < order.len() {
        let v = order[i];
        for idx in 0..adj[v].len() {
            let u = adj[v][idx];
            if u != parent[v] {
                parent[u] = v;
                order.push(u);
            }
        }
        i += 1;
    }
    let mut best = vec![vec![0i64; LEVELS]; n];
    for &v in order.iter().rev() {
        for j in 0..LEVELS {
            let next = (j + 1).min(LEVELS - 1);
            let mut take = (coins[v] >> j) - k;
            let mut halve = coins[v] >> (j + 1);
            for &u in &adj[v] {
                if u != parent[v] {
                    take += best[u][j];
                    halve += best[u][next];
                }
            }
            best[v][j] = take.max(halve);
        }
    }
    best[0][0]
}

fn main() {
    let (count, rounds, n) = (6usize, 2i64, 100000i64);
    let reaches = [1i64, 3, 100000];
    let mut seed = 2920i64;
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<i64>, i64)> = Vec::new();
    for c in 0..count {
        let mut edges = Vec::new();
        for i in 1..n {
            let parent = i - 1 - next_random(&mut seed) % i.min(reaches[c % 3]);
            edges.push(vec![parent, i]);
        }
        let coins: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 10001).collect();
        let k = next_random(&mut seed) % 10001;
        cases.push((edges, coins, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (edges, coins, k) in &cases {
            check = (check * 31 + maximum_points(edges, coins, *k) + round) % 1000000007;
        }
    }
    println!("{count} trees of {n}, {rounds} rounds: checksum {check}");
}
