// LeetCode #2673: Make Costs of Paths Equal in a Binary Tree -- the ★ arm
// in Rust, benched: from the last parent up to the root, the two
// children's heaviest paths are evened and the heavier added to the
// parent, the same workload as costs.kara.

fn min_increments(n: usize, cost: &[i64]) -> i64 {
    let mut below = cost.to_vec();
    let mut raised = 0;
    for i in (0..n / 2).rev() {
        let left = below[2 * i + 1];
        let right = below[2 * i + 2];
        raised += (left - right).abs();
        below[i] += left.max(right);
    }
    raised
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % n
}

fn main() {
    let n: i64 = (1 << 17) - 1;
    let mut seed = 2673i64;
    let mut cost: Vec<i64> = Vec::new();
    for _ in 0..n {
        cost.push(1 + place(&mut seed, 10000));
    }
    let mut check: i64 = 0;
    for p in 0..600i64 {
        for _ in 0..1000 {
            let k = place(&mut seed, n) as usize;
            cost[k] = 1 + place(&mut seed, 10000);
        }
        let answer = min_increments(n as usize, &cost);
        check = (check * 1009 + answer + p) % 1000000007;
    }
    println!("600 passes over {} nodes: checksum {}", n, check);
}
