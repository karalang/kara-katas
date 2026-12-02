// LeetCode #2972: Count the Number of Incremovable Subarrays II -- Rust
// mirror of removable.kara (★): two pointers, the kept prefix growing and
// the first suffix start above its last number moving right with it.

fn incremovable_subarray_count(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut a = 0;
    while a + 1 < n && nums[a] < nums[a + 1] {
        a += 1;
    }
    if a == n - 1 {
        return (n * (n + 1) / 2) as i64;
    }
    let mut k = n - 1;
    while nums[k - 1] < nums[k] {
        k -= 1;
    }
    let mut count = 0i64;
    for i in 0..a + 2 {
        while i > 0 && k < n && nums[k] <= nums[i - 1] {
            k += 1;
        }
        count += (n - k + 1) as i64;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (200, 5i64);
    let mut seed = 2972i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let mut v: Vec<i64> = Vec::new();
        let mut x = 0;
        for _ in 0..100000 {
            x += 1 + next_random(&mut seed) % 3;
            v.push(x);
        }
        let at = (next_random(&mut seed) % 100000) as usize;
        v[at] = (v[at] - 5).max(1);
        cases.push(v);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + incremovable_subarray_count(nums) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{count} lists of 100000 numbers, {rounds} rounds: checksum {check}");
}
