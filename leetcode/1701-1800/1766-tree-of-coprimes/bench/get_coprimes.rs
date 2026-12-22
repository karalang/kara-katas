// LeetCode #1766 bench -- Rust: the star arm (per-value ancestor
// stacks over a DFS, coprime value lists precomputed once from
// the gcd) on 10 rounds of a 100000-node binary heap-shaped tree,
// values 1..50 from the LCG. Children are implicit in the heap
// shape (2i+1, 2i+2), so no edge list is built.

fn gcd(a: i64, b: i64) -> i64 {
    if b == 0 { a } else { gcd(b, a % b) }
}

fn coprime_lists() -> Vec<Vec<i64>> {
    (0..51)
        .map(|a| (1..51).filter(|&b| gcd(a, b) == 1).collect())
        .collect()
}

fn dfs(
    node: usize,
    depth: i64,
    nums: &[i64],
    coprimes: &[Vec<i64>],
    stacks: &mut [Vec<(i64, i64)>],
    ans: &mut [i64],
) {
    let v = nums[node] as usize;
    let mut best_depth: i64 = -1;
    let mut best: i64 = -1;
    for &u in &coprimes[v] {
        if let Some(&(d, anc)) = stacks[u as usize].last() {
            if d > best_depth {
                best_depth = d;
                best = anc;
            }
        }
    }
    ans[node] = best;
    stacks[v].push((depth, node as i64));
    for k in 1..3 {
        let child = 2 * node + k;
        if child < nums.len() {
            dfs(child, depth + 1, nums, coprimes, stacks, ans);
        }
    }
    stacks[v].pop();
}

fn main() {
    let coprimes = coprime_lists();
    let mut seed: i64 = 1766;
    let mut check: i64 = 0;
    for _ in 0..10 {
        let mut nums = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            nums.push(1 + (seed / 65536) % 50);
        }
        let mut ans = vec![-1i64; 100000];
        let mut stacks: Vec<Vec<(i64, i64)>> = vec![Vec::new(); 51];
        dfs(0, 0, &nums, &coprimes, &mut stacks, &mut ans);
        check = (check * 131 + ans.len() as i64 + 2) % 1000000007;
        for x in ans {
            check = (check * 131 + x + 2) % 1000000007;
        }
    }
    println!("10 rounds of 100000 nodes: checksum {}", check);
}
