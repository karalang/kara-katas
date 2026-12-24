// LeetCode #2340 bench -- Rust: the star arm (one pass for the
// first minimum and last maximum, crossing saves one swap) on
// 20000 random cases from the LCG: length 1..100, values 1..100.

fn minimum_swaps(nums: &[i64]) -> i64 {
    if nums.is_empty() {
        return 0;
    }
    let mut lo = nums[0];
    let mut hi = nums[0];
    let mut first_min = 0i64;
    let mut last_max = 0i64;
    for i in 1..nums.len() {
        if nums[i] < lo {
            lo = nums[i];
            first_min = i as i64;
        }
        if nums[i] >= hi {
            hi = nums[i];
            last_max = i as i64;
        }
    }
    let mut ans = first_min + (nums.len() as i64 - 1 - last_max);
    if first_min > last_max {
        ans -= 1;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2340;
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let n = 1 + next_random(&mut seed) % 100;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            nums.push(1 + next_random(&mut seed) % 100);
        }
        let got = minimum_swaps(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("20000 random cases: checksum {}", check);
}
