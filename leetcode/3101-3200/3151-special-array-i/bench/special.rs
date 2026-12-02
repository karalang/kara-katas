// LeetCode #3151 -- the ★ arm in Rust: each value against the one
// before it, returning false at the first pair of the same parity.

fn is_array_special(nums: &[i64]) -> bool {
    for i in 1..nums.len() {
        if nums[i] % 2 == nums[i - 1] % 2 {
            return false;
        }
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3151i64;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10000 {
        let start = next_random(&mut seed) % 2;
        let mut nums: Vec<i64> = (0..100i64).map(|i| 2 * (next_random(&mut seed) % 50) + 1 - (start + i) % 2).collect();
        if next_random(&mut seed) % 4 == 0 {
            nums[99] = nums[98];
        }
        arrays.push(nums);
    }
    let mut special = 0i64;
    let mut check = 0i64;
    for _ in 0..90 {
        for (case, nums) in arrays.iter().enumerate() {
            if is_array_special(nums) {
                special += 1;
                check = (check * 31 + case as i64) % 1000000007;
            }
        }
    }
    println!("10000 arrays of 100 values, 90 rounds: {special} special, checksum {check}");
}
