// LeetCode #1437 bench -- Rust: the star arm (last-one scan), same workload.
fn k_length_apart(nums: &[i32], k: i32) -> bool {
    let mut last: i64 = -1;
    for (i, &x) in nums.iter().enumerate() {
        if x == 1 {
            if last >= 0 && (i as i64) - last - 1 < k as i64 { return false; }
            last = i as i64;
        }
    }
    true
}
fn main() {
    let mut seed: i64 = 1437;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut nums = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            nums.push(if nums.len() % 100 == 0 { 1 } else { 0 });
        }
        check = (check * 131 + if k_length_apart(&nums, 99) { 1 } else { 0 }) % 1000000007;
    }
    println!("200 rounds of 100000 numbers: checksum {}", check);
}
