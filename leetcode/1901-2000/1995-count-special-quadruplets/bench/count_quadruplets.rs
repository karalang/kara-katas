// LeetCode #1995: Count Special Quadruplets -- bench, the ★ arm in Rust

fn count_quadruplets(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut gaps = vec![0i64; 101];
    let mut total = 0;
    for b in (1..n - 2).rev() {
        let c = b + 1;
        for d in c + 1..n {
            let gap = nums[d] - nums[c];
            if gap > 0 {
                gaps[gap as usize] += 1;
            }
        }
        for a in 0..b {
            let sum = nums[a] + nums[b];
            if sum <= 100 {
                total += gaps[sum as usize];
            }
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1995;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let nums: Vec<i64> = (0..50).map(|_| 1 + next_random(&mut seed) % 30).collect();
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for _ in 0..30000 {
        check = (check * 31 + count_quadruplets(&lists[(check % 10) as usize])) % 1000000007;
    }
    println!("30000 calls: checksum {}", check);
}
