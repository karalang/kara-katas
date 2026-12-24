// LeetCode #3419 bench -- Rust: the star arm
// (binary search the weight cap, DFS reachability
// on the reversed graph per cap) on 3 graphs from
// the LCG, each n = 20000 with 100000 edges (the
// constraint maximum): a chain i -> i - 1 so the
// answer always exists, plus 80001 random edges.
// Weights are 1 + next % 1000000, so at most 32768
// from this LCG. Threshold is 1. The checksum folds
// in each answer. Generation is inside the timed
// region.

fn reachable(rev: &[Vec<(i64, i64)>], n: i64, cap: i64) -> bool {
    let mut seen = vec![false; n as usize];
    let mut stack: Vec<i64> = vec![0];
    seen[0] = true;
    let mut count = 1;
    while let Some(u) = stack.pop() {
        for &(a, w) in &rev[u as usize] {
            if w <= cap && !seen[a as usize] {
                seen[a as usize] = true;
                count += 1;
                stack.push(a);
            }
        }
    }
    count == n
}

fn min_max_weight(n: i64, edges: &[Vec<i64>], threshold: i64) -> i64 {
    if n <= 1 {
        return 0;
    }
    if threshold == 0 {
        return -1;
    }
    let mut rev: Vec<Vec<(i64, i64)>> = vec![Vec::new(); n as usize];
    let mut max_w = 0;
    for e in edges {
        rev[e[1] as usize].push((e[0], e[2]));
        max_w = max_w.max(e[2]);
    }
    if !reachable(&rev, n, max_w) {
        return -1;
    }
    let (mut lo, mut hi) = (0, max_w);
    while lo < hi {
        let mid = (lo + hi) / 2;
        if reachable(&rev, n, mid) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 20000;
    let mut seed: i64 = 3419;
    let mut check: i64 = 0;
    for _q in 0..3 {
        let mut edges: Vec<Vec<i64>> = Vec::new();
        for i in 1..n {
            let w = 1 + next_random(&mut seed) % 1000000;
            edges.push(vec![i, i - 1, w]);
        }
        for _i in 0..80001 {
            let a = next_random(&mut seed) % n;
            let b = next_random(&mut seed) % n;
            let w = 1 + next_random(&mut seed) % 1000000;
            edges.push(vec![a, b, w]);
        }
        let got = min_max_weight(n, &edges, 1);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    println!("3 queries: checksum {}", check);
}
