// Bench for LeetCode #3698: the star arm on
// 5000 cases generated in the loop. The LCG
// seeded 3698 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// mountain array of length 2000: the peak sits
// in the middle third (chosen by a draw), the
// array rises by 3 plus a jitter bit per step
// to the peak and falls the same way after it,
// so exactly the two splits around the peak
// are valid and the answer is the smaller of
// their sum differences (answers run from 0 to
// 1997351). Each case runs the star arm: walk
// the rising run from the start and the
// falling run from the end to bound the valid
// left lengths, sum the array, and price the
// at most two candidates; generation is inside
// the timed region for every implementation.
// The sink folds each answer + 1 with
// fold(check, v) = (check * 131 + v) %
// 1000000007 and prints "5000 cases: checksum
// N".

fn split_array(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    if n < 2 {
        return -1;
    }
    let mut left_max: i64 = 1;
    while left_max < n
        && nums[(left_max - 1) as usize]
            < nums[left_max as usize]
    {
        left_max += 1;
    }
    let mut right_min: i64 = n - 1;
    while right_min > 0
        && nums[(right_min - 1) as usize]
            > nums[right_min as usize]
    {
        right_min -= 1;
    }
    let lo = right_min.max(1);
    let hi = left_max.min(n - 1);
    if lo > hi {
        return -1;
    }
    let total: i64 = nums.iter().sum();
    let mut pref: i64 =
        nums[..lo as usize].iter().sum();
    let mut best = (total - 2 * pref).abs();
    for len in lo + 1..=hi {
        pref += nums[(len - 1) as usize];
        best = best.min((total - 2 * pref).abs());
    }
    best
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3698;
    let mut check: i64 = 0;
    for _case in 0..5000 {
        let n: i64 = 2000;
        let peak = n / 3
            + next_random(&mut state) % (n / 3);
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..n {
            let jitter =
                next_random(&mut state) % 2;
            if i < peak {
                nums.push((i + 1) * 3 + jitter);
            } else if i > peak {
                nums.push((n - i) * 3 + jitter);
            } else {
                nums.push(
                    3 * peak.max(n - peak)
                        + 10
                        + jitter,
                );
            }
        }
        check = fold(check, split_array(&nums) + 1);
    }
    println!("5000 cases: checksum {}", check);
}
