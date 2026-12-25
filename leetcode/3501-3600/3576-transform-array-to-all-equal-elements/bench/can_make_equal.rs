// Bench for LeetCode #3576: the star arm on
// 30 cases of n = 100000 with k = 50000,
// generated in the loop from the LCG (seed
// 3576, continuing across cases): each
// value is 1 - 2 * (draw % 2), so 1 or -1
// with equal chance, and the budget sits at
// the mean forced-flip count, so about half
// the cases answer true. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer as a bit, got = 1 for true and 0
// for false, as check = (check * 131 + got
// % 1000000007) % 1000000007 and prints "30
// cases: checksum N".

fn can_make_equal(nums: &[i64], k: i64) -> bool {
    let n = nums.len();
    if n <= 1 {
        return true;
    }
    for target in [1i64, -1] {
        let mut carry = false;
        let mut ops: i64 = 0;
        for i in 0..n - 1 {
            let eff = if carry { -nums[i] } else { nums[i] };
            if eff != target {
                ops += 1;
                carry = true;
            } else {
                carry = false;
            }
        }
        let last = if carry { -nums[n - 1] } else { nums[n - 1] };
        if last == target && ops <= k {
            return true;
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3576;
    let mut check: i64 = 0;
    for _case in 0..30 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            nums.push(1 - 2 * (next_random(&mut seed) % 2));
        }
        let got = if can_make_equal(&nums, 50000) { 1 } else { 0 };
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("30 cases: checksum {}", check);
}
