// LeetCode #2925: Maximum Score After Applying Operations on a Tree --
// the bench's Rust mirror (see score.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maximum_score_after_operations(edges: &[Vec<i64>], values: &[i64]) -> i64 {
    let n = values.len();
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
    let mut keep = vec![0i64; n];
    for &v in order.iter().rev() {
        let mut below = 0;
        let mut leaf = true;
        for &u in &adj[v] {
            if u != parent[v] {
                below += keep[u];
                leaf = false;
            }
        }
        keep[v] = if leaf { values[v] } else { values[v].min(below) };
    }
    values.iter().sum::<i64>() - keep[0]
}

fn main() {
    let (count, rounds, n) = (90usize, 3i64, 20000i64);
    let reaches = [1i64, 3, 100000];
    let mut seed = 2925i64;
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<i64>)> = Vec::new();
    for c in 0..count {
        let mut edges = Vec::new();
        for i in 1..n {
            let parent = i - 1 - next_random(&mut seed) % i.min(reaches[c % 3]);
            edges.push(vec![parent, i]);
        }
        let values: Vec<i64> = (0..n)
            .map(|_| {
                let hi = next_random(&mut seed);
                1 + (hi * 32768 + next_random(&mut seed)) % 1000000000
            })
            .collect();
        cases.push((edges, values));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (edges, values) in &cases {
            check = (check * 31 + maximum_score_after_operations(edges, values) + round) % 1000000007;
        }
    }
    println!("{count} trees of {n}, {rounds} rounds: checksum {check}");
}
