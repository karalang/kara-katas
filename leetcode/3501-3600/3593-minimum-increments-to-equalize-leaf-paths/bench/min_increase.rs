// Bench for LeetCode #3593: the star arm on
// 3 cases of n = 100000 (the constraint
// ceiling), random recursive trees generated
// in the loop. For case c an LCG seeded
// 3593 + c * 1000003 (seed = (seed *
// 1103515245 + 12345) % 2147483648, output
// seed / 65536) draws node 0's cost uniform
// in 1..10^9, then for each node i >= 1 a
// parent uniform below i and a cost uniform
// in 1..10^9. Generation is inside the
// timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + ans + 1) % 1000000007 and
// prints "3 cases: checksum N".

fn min_increase(n: usize, edges: &[Vec<i64>],
                cost: &[i64]) -> i64 {
    if n <= 1 {
        return 0;
    }
    let mut adj: Vec<Vec<i64>> = vec![Vec::new(); n];
    for e in edges {
        adj[e[0] as usize].push(e[1]);
        adj[e[1] as usize].push(e[0]);
    }
    let mut parent: Vec<i64> = vec![-1; n];
    let mut order: Vec<i64> = vec![0];
    let mut idx: usize = 0;
    while idx < order.len() {
        let u = order[idx];
        for v in &adj[u as usize] {
            if *v != parent[u as usize] {
                parent[*v as usize] = u;
                order.push(*v);
            }
        }
        idx += 1;
    }
    let mut down: Vec<i64> = vec![0; n];
    let mut ans: i64 = 0;
    for pos in (0..order.len()).rev() {
        let u = order[pos];
        let mut best: i64 = 0;
        for v in &adj[u as usize] {
            if parent[*v as usize] == u
                && down[*v as usize] > best
            {
                best = down[*v as usize];
            }
        }
        for v in &adj[u as usize] {
            if parent[*v as usize] == u
                && down[*v as usize] < best
            {
                ans += 1;
            }
        }
        down[u as usize] = cost[u as usize] + best;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut check: i64 = 0;
    for c in 0..3i64 {
        let mut seed = 3593 + c * 1000003;
        let mut edges: Vec<Vec<i64>> = Vec::new();
        let mut cost: Vec<i64> = Vec::new();
        cost.push(1 + next_random(&mut seed) % 1000000000);
        for i in 1..100000i64 {
            let parent = next_random(&mut seed) % i;
            edges.push(vec![parent, i]);
            cost.push(1 + next_random(&mut seed) % 1000000000);
        }
        let ans = min_increase(100000, &edges, &cost);
        check = (check * 131 + ans + 1) % 1000000007;
    }
    println!("3 cases: checksum {}", check);
}
