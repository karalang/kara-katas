// Bench for LeetCode #3738: the star arm on 3000
// cases generated in the loop, each 1024 values
// in 0..7 from the LCG seeded 3738 (state =
// (state * 1103515245 + 12345) % 2147483648, draw
// = state / 65536; one draw per value, value =
// draw % 8), continuing across cases. Each case
// builds prefix and suffix non-decreasing runs
// and tries every index as the replaced element;
// generation is inside the timed region for every
// implementation. The sink folds each answer with
// fold(check, ans) = ((check * 131 + ans) %
// 1000000007 + 1000000007) % 1000000007 and
// prints "3000 cases: checksum N".

fn longest_non_decreasing_after_replacement(nums: &[i64]) -> i64 {
    let n = nums.len();
    if n == 0 {
        return 0;
    }
    let mut left: Vec<i64> = Vec::new();
    for i in 0..n {
        if i > 0 && nums[i - 1] <= nums[i] {
            left.push(left[i - 1] + 1);
        } else {
            left.push(1);
        }
    }
    let mut right: Vec<i64> = vec![1; n];
    let mut i = n as i64 - 2;
    while i >= 0 {
        let u = i as usize;
        if nums[u] <= nums[u + 1] {
            right[u] = right[u + 1] + 1;
        }
        i -= 1;
    }
    let mut best: i64 = 1;
    for i in 0..n {
        let l = if i > 0 { left[i - 1] } else { 0 };
        let r = if i + 1 < n {
            right[i + 1]
        } else {
            0
        };
        let cand = if i == 0 || i == n - 1
            || nums[i - 1] <= nums[i + 1]
        {
            l + 1 + r
        } else if l > r {
            l + 1
        } else {
            r + 1
        };
        if cand > best {
            best = cand;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3738;
    let mut check: i64 = 0;
    for _case in 0..3000 {
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..1024 {
            nums.push(next_random(&mut seed) % 8);
        }
        check = ((check * 131
            + longest_non_decreasing_after_replacement(&nums))
            % 1000000007 + 1000000007)
            % 1000000007;
    }
    println!("3000 cases: checksum {}",
        check);
}
