// LeetCode #3544 bench -- Rust: the
// star arm (memoized DFS over (node,
// since, parity)) on 12 random
// recursive trees generated in the
// loop from the LCG (seed 3544).
// Each case has n = 20000: for i >=
// 1 one draw for the parent in 0..i,
// then n values in -50000..=50000;
// the arm is asked k = 50, so its
// table is n * 51 * 2 states.
// Generation is inside the timed
// region. The checksum folds in
// every answer as check = (check *
// 131 + got + 1) % 1000000007.

fn best_subtree(node: i64, parent: i64,
                since: i64, parity: i64,
                adj: &Vec<Vec<i64>>,
                nums: &Vec<i64>, k: i64,
                memo: &mut Vec<i64>,
                seen: &mut Vec<bool>) -> i64 {
    let idx = ((node * (k + 1) + since) * 2
        + parity) as usize;
    if seen[idx] {
        return memo[idx];
    }
    let own = if parity == 1 {
        -nums[node as usize]
    } else {
        nums[node as usize]
    };
    let child_since = (since + 1).min(k);
    let mut best = own;
    for &nb in adj[node as usize].iter() {
        if nb != parent {
            best += best_subtree(nb, node,
                child_since, parity, adj, nums,
                k, memo, seen);
        }
    }
    if since >= k {
        let inv_since = 1.min(k);
        let mut flipped = -own;
        for &nb in adj[node as usize].iter() {
            if nb != parent {
                flipped += best_subtree(nb, node,
                    inv_since, 1 - parity, adj,
                    nums, k, memo, seen);
            }
        }
        if flipped > best {
            best = flipped;
        }
    }
    memo[idx] = best;
    seen[idx] = true;
    best
}

fn subtree_inversion_sum(edges: &Vec<[i64; 2]>,
                         nums: &Vec<i64>,
                         k: i64) -> i64 {
    let n = nums.len() as i64;
    let mut adj: Vec<Vec<i64>> =
        vec![Vec::new(); n as usize];
    for e in edges.iter() {
        adj[e[0] as usize].push(e[1]);
        adj[e[1] as usize].push(e[0]);
    }
    let mut memo = vec![0i64; (n * (k + 1) * 2) as usize];
    let mut seen = vec![false; (n * (k + 1) * 2) as usize];
    best_subtree(0, -1, k, 0, &adj, nums, k,
                 &mut memo, &mut seen)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 20000;
    let mut seed: i64 = 3544;
    let mut check: i64 = 0;
    for _case in 0..12 {
        let mut edges: Vec<[i64; 2]> = Vec::new();
        for i in 1..n {
            let parent = next_random(&mut seed) % i;
            edges.push([parent, i]);
        }
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..n {
            nums.push(next_random(&mut seed)
                % 100001 - 50000);
        }
        let got =
            subtree_inversion_sum(&edges, &nums, 50);
        check = (check * 131 + got + 1) % 1000000007;
    }
    println!("12 cases: checksum {}", check);
}
