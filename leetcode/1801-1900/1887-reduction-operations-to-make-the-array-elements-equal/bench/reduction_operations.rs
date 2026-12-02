// LeetCode #1887: Reduction Operations to Make the Array Elements Equal -- the
// bench in Rust: the same ★ algorithm and workload as reduction_operations.kara.

fn reduction_operations(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort_unstable();
    let mut below = 0;
    let mut ops = 0;
    for i in 1..sorted.len() {
        if sorted[i] != sorted[i - 1] {
            below += 1;
        }
        ops += below;
    }
    ops
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1887i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        let a: Vec<i64> = (0..50000).map(|_| 1 + next_random(&mut seed) % 50000).collect();
        cases.push(a);
    }
    let mut check: i64 = 0;
    for call in 0..300i64 {
        let nums = &cases[((check * 7 + call) % 20) as usize];
        check = (check * 31 + reduction_operations(nums)) % 1000000007;
    }
    println!("300 calls: checksum {}", check);
}
