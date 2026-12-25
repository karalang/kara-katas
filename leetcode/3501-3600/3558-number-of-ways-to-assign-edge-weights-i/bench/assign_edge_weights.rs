// LeetCode #3558 bench -- Rust: the
// star arm (adjacency list, breadth-
// first levels from the root 1,
// answer 2^(d-1) modulo 1000000007 by
// binary exponentiation for the
// deepest depth d) on 20 trees of
// 20000 nodes generated in the loop
// from the LCG (seed 3558), each node
// i > 1 attached to a uniform earlier
// node. Generation is inside the
// timed region. The checksum folds in
// every answer as check = (check *
// 131 + got + 1) % 1000000007.

fn pow_mod(base: i64, exp: i64) -> i64 {
    let mut result: i64 = 1;
    let mut b = base % 1000000007;
    let mut e = exp;
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % 1000000007;
        }
        b = b * b % 1000000007;
        e /= 2;
    }
    result
}

fn assign_edge_weights(edges: &Vec<Vec<i64>>)
        -> i64 {
    if edges.is_empty() {
        return 0;
    }
    let n = edges.len() + 1;
    let mut adj: Vec<Vec<i64>> =
        vec![Vec::new(); n + 1];
    for e in edges.iter() {
        adj[e[0] as usize].push(e[1]);
        adj[e[1] as usize].push(e[0]);
    }
    let mut depth: Vec<i64> = vec![-1; n + 1];
    depth[1] = 0;
    let mut frontier: Vec<i64> = vec![1];
    let mut d: i64 = 0;
    while !frontier.is_empty() {
        let mut next: Vec<i64> = Vec::new();
        for u in frontier.iter() {
            for v in adj[*u as usize].iter() {
                if depth[*v as usize] == -1 {
                    depth[*v as usize] = d + 1;
                    next.push(*v);
                }
            }
        }
        if !next.is_empty() {
            d += 1;
        }
        frontier = next;
    }
    pow_mod(2, d - 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3558;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut edges: Vec<Vec<i64>> =
            Vec::new();
        for i in 2..20001 {
            let parent =
                1 + next_random(&mut seed)
                    % (i - 1);
            edges.push(vec![parent, i]);
        }
        let got = assign_edge_weights(&edges);
        check = (check * 131 + got + 1)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
