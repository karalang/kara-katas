// LeetCode #3357 -- the bench in Rust, the ★ arm: a binary search on the
// answer d, with fill-in values x = lo + d and y = hi - d, and each run
// of missing values checked against its ends.

fn fits(nums: &Vec<i64>, d: i64) -> bool {
    let n = nums.len();
    let mut lo = i64::MAX;
    let mut hi = i64::MIN;
    for i in 0..n {
        if nums[i] == -1 {
            continue;
        }
        if i > 0 && nums[i - 1] != -1 && (nums[i] - nums[i - 1]).abs() > d {
            return false;
        }
        if (i > 0 && nums[i - 1] == -1) || (i + 1 < n && nums[i + 1] == -1) {
            lo = lo.min(nums[i]);
            hi = hi.max(nums[i]);
        }
    }
    if lo > hi {
        return true;
    }
    let x = lo + d;
    let y = (hi - d).max(x);
    let mut i = 0;
    while i < n {
        if nums[i] != -1 {
            i += 1;
            continue;
        }
        let start = i;
        while i < n && nums[i] == -1 {
            i += 1;
        }
        let mut ends: Vec<i64> = Vec::new();
        if start > 0 {
            ends.push(nums[start - 1]);
        }
        if i < n {
            ends.push(nums[i]);
        }
        let one = [x, y].iter().any(|&c| ends.iter().all(|&e| (e - c).abs() <= d));
        if one {
            continue;
        }
        if ends.len() == 2 && i - start >= 2 && y - x <= d {
            let (a, b) = (ends[0], ends[1]);
            if ((a - x).abs() <= d && (b - y).abs() <= d) || ((a - y).abs() <= d && (b - x).abs() <= d) {
                continue;
            }
        }
        return false;
    }
    true
}

fn min_difference(nums: &Vec<i64>) -> i64 {
    let mut lo = 0;
    let mut hi = 1000000000;
    while lo < hi {
        let mid = (lo + hi) / 2;
        if fits(nums, mid) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 4 arrays of 10^5 values, the constraints' most, all drawn before any
    // is answered: a walk that steps by up to 1000 either way from 5 * 10^8,
    // with about one in three missing
    let mut seed: i64 = 3357;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4 {
        let mut nums: Vec<i64> = Vec::new();
        let mut level: i64 = 500000000;
        for _ in 0..100000 {
            level += next_random(&mut seed) % 2001 - 1000;
            nums.push(if next_random(&mut seed) % 3 == 0 { -1 } else { level });
        }
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for nums in &arrays {
        let got = min_difference(nums);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("{} arrays of 100000 values: sum {}, checksum {}", arrays.len(), total, check);
}
