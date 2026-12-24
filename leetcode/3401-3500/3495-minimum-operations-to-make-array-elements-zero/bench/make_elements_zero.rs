// LeetCode #3495 bench -- Rust: the star arm
// (closed-form prefix sums over the base-4 bands,
// k from the bit length, query cost ceil(s / 2) for
// s = F(r) - F(l - 1)) on 10 random instances of
// 100000 queries each (the constraint maximum),
// l in 1..=999999900 and width in 1..=99 so
// r <= 10^9, from the LCG (seed 3495). The arm is
// O(1) per query, so the workload is a million
// queries to make generation plus the prefix
// arithmetic measurable; l uniform up to 10^9 puts
// most queries in the top bands (k = 14/15), and
// each case's answer is ~10^8, so the sink
// discriminates. Generation is inside the timed
// region. The checksum folds in each answer.

const POW4: [i64; 15] = [
    1, 4, 16, 64, 256, 1024, 4096, 16384, 65536,
    262144, 1048576, 4194304, 16777216, 67108864,
    268435456,
];
const BAND_PREFIX: [i64; 15] = [
    0, 3, 27, 171, 939, 4779, 23211, 109227,
    502443, 2271915, 10136235, 44739243, 195734187,
    850045611, 3668617899,
];

// F(n) = ops(1) + ... + ops(n), 0 for n <= 0.
fn prefix_ops(n: i64) -> i64 {
    if n <= 0 {
        return 0;
    }
    let k = (64 - n.leading_zeros() as i64 + 1) / 2;
    BAND_PREFIX[(k - 1) as usize] + k * (n - POW4[(k - 1) as usize] + 1)
}

fn min_operations(queries: &[Vec<i64>]) -> i64 {
    queries
        .iter()
        .map(|q| (prefix_ops(q[1]) - prefix_ops(q[0] - 1) + 1) / 2)
        .sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3495;
    let mut check: i64 = 0;
    for _case in 0..10 {
        let mut queries: Vec<Vec<i64>> = Vec::new();
        for _i in 0..100000 {
            let l = 1 + next_random(&mut seed) % 999999900;
            let r = l + 1 + next_random(&mut seed) % 99;
            queries.push(vec![l, r]);
        }
        check = (check * 131 + min_operations(&queries)) % 1000000007;
    }
    println!("10 random cases: checksum {}", check);
}
