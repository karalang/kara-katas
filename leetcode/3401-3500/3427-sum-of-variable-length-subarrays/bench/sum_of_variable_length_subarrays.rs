// LeetCode #3427 bench -- Rust: the star arm
// (prefix sums, each subarray a prefix difference)
// on 200 arrays from the LCG, each 50000 values in
// 1..1000, far beyond the constraint box (n <= 100)
// so the scan is measurable. The checksum folds in
// each answer. Generation is inside the timed
// region.

fn subarray_sum(nums: &[i64]) -> i64 {
    let mut prefix: Vec<i64> = vec![0];
    prefix.extend(nums.iter().scan(0i64, |sum, x| {
        *sum += x;
        Some(*sum)
    }));
    (0..nums.len())
        .map(|i| {
            if nums[i] < 0 {
                0
            } else {
                prefix[i + 1] - prefix[(i as i64 - nums[i]).max(0) as usize]
            }
        })
        .sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3427;
    let mut check: i64 = 0;
    for _q in 0..200 {
        let mut nums: Vec<i64> = Vec::new();
        for _v in 0..50000 {
            nums.push(1 + next_random(&mut seed) % 1000);
        }
        let got = subarray_sum(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 queries: checksum {}", check);
}
