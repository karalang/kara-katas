// LeetCode #3452 bench -- Rust: the star arm (mark the losers
// of each distance-k pair with one zip pass over the shifted
// slices, then sum the unmarked) on 2000 random arrays from the
// LCG: 8000..12000 values in 0..999, k in 1..floor(n / 2). The
// checksum folds in each case's answer.

fn sum_of_good_numbers(nums: &[i64], k: usize) -> i64 {
    let n = nums.len();
    if k >= n {
        return nums.iter().sum();
    }
    let mut bad = vec![false; n];
    for (i, (a, b)) in nums[..n - k].iter().zip(nums[k..].iter()).enumerate() {
        if a <= b {
            bad[i] = true;
        }
        if b <= a {
            bad[i + k] = true;
        }
    }
    let mut total: i64 = 0;
    for (v, is_bad) in nums.iter().zip(bad.iter()) {
        if !is_bad {
            total += v;
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3452;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = (8000 + next_random(&mut seed) % 4001) as usize;
        let k = (1 + next_random(&mut seed) % (n as i64 / 2)) as usize;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(next_random(&mut seed) % 1000);
        }
        check = (check * 131 + sum_of_good_numbers(&nums, k)) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
