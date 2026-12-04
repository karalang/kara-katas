// LeetCode #3388 bench -- mirrors splits.kara: both conditions read from
// Z-arrays, one for the whole array and one for each suffix nums[i..].

fn z_array(s: &[i64]) -> Vec<usize> {
    let n = s.len();
    let mut z = vec![0usize; n];
    if n == 0 {
        return z;
    }
    z[0] = n;
    let (mut left, mut right) = (0, 0);
    for k in 1..n {
        if k < right {
            z[k] = (right - k).min(z[k - left]);
        }
        while k + z[k] < n && s[z[k]] == s[k + z[k]] {
            z[k] += 1;
        }
        if k + z[k] > right {
            left = k;
            right = k + z[k];
        }
    }
    z
}

fn beautiful_splits(nums: &[i64]) -> i64 {
    let n = nums.len();
    let whole = z_array(nums);
    let mut count = 0;
    for i in 1..n {
        let rest = z_array(&nums[i..]);
        for j in i + 1..n {
            let len = j - i;
            if (len >= i && whole[i] >= i) || (n - j >= len && rest[len] >= len) {
                count += 1;
            }
        }
    }
    count
}

// ---- the bench --------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 5000 values, the constraints' most, from 0 to 2, drawn once; then
    // 2 rounds, the r-th setting one value anew and counting again
    let mut seed = 3388;
    let n = 5000;
    let mut nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 3).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..2 {
        nums[r * 7919 % n] = next_random(&mut seed) % 3;
        let got = beautiful_splits(&nums);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("2 rounds over 5000 values: sum {}, checksum {}", total, check);
}
