// LeetCode #2680: Maximum OR -- benchmark. The ★ arm's answer: the ORs
// of the numbers after each place, then every place tried as the one
// doubled k times with the OR of those before it. The same workload as
// maximum_or.kara.

fn maximum_or(nums: &[i64], k: i64) -> i64 {
    let n = nums.len();
    let mut after = vec![0i64; n + 1];
    for i in (0..n).rev() {
        after[i] = after[i + 1] | nums[i];
    }
    let mut before = 0;
    let mut best = 0;
    for i in 0..n {
        best = best.max(before | (nums[i] << k) | after[i + 1]);
        before |= nums[i];
    }
    best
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
    let n = 200000;
    let mut seed = 2680;
    let mut nums: Vec<i64> = Vec::new();
    for _ in 0..n {
        nums.push(place(&mut seed, 1048576) + 1);
    }
    let mut check = 0i64;
    for pass in 0..500 {
        for _ in 0..1000 {
            let i = place(&mut seed, n) as usize;
            nums[i] = place(&mut seed, 1048576) + 1;
        }
        let k = pass % 15 + 1;
        check = (check * 1009 + maximum_or(&nums, k) % 1000000007 + pass) % 1000000007;
    }
    println!("500 passes over 200000 numbers: checksum {}", check);
}
