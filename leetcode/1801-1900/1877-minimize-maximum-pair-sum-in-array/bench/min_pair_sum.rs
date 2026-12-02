// LeetCode #1877: Minimize Maximum Pair Sum in Array -- the bench in Rust:
// the same ★ algorithm and workload as min_pair_sum.kara.

fn min_pair_sum(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let n = sorted.len();
    let mut most = 0;
    for i in 0..n / 2 {
        most = most.max(sorted[i] + sorted[n - 1 - i]);
    }
    most
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1877;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..200 {
        let nums: Vec<i64> = (0..10000).map(|_| 1 + next_random(&mut seed) % 100000).collect();
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for call in 0..1000i64 {
        let most = min_pair_sum(&lists[((check * 7 + call) % 200) as usize]);
        check = (check * 31 + most) % 1000000007;
    }
    println!("1000 calls: checksum {check}");
}
