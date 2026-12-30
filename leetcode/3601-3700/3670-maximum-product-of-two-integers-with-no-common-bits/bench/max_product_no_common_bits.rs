// Bench for LeetCode #3670: the star arm on
// 200 cases generated in the loop. The LCG
// seeded 3670 -- state = (state * 1103515245
// + 12345) % 2147483648 -- continues across
// cases, and each case is 10000 elements,
// each element state % 4095 + 1 after one
// LCG step, so values span 1..4095 and the
// SOS table is 4096 wide: about 25000 DP
// steps against 10000 seeded and queried
// elements per case. Each answer folds into
// the sink as check = (check * 131 + ans) %
// 1000000007. Generation is inside the timed
// region for every implementation. Prints
// "200 cases: checksum N".
//

fn max_product_no_common_bits(
        nums: &[i64]) -> i64 {
    let max_val = nums.iter().copied()
        .max().unwrap_or(0);
    let width = 64 - max_val.leading_zeros()
        as i64;
    let size = 1i64 << width;
    let mut dp = vec![0i64; size as usize];
    for &x in nums {
        dp[x as usize] = x;
    }
    for bit in 0..width {
        let step = 1i64 << bit;
        let mut base = 0i64;
        while base < size {
            for mask in base + step
                    ..base + 2 * step {
                if dp[(mask - step) as usize]
                        > dp[mask as usize] {
                    dp[mask as usize] =
                        dp[(mask - step) as usize];
                }
            }
            base += 2 * step;
        }
    }
    let full = size - 1;
    let mut best = 0i64;
    for &x in nums {
        let cand = x * dp[(full ^ x) as usize];
        if cand > best {
            best = cand;
        }
    }
    best
}

fn main() {
    let mut state: i64 = 3670;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut nums: Vec<i64> =
            Vec::with_capacity(10000);
        for _i in 0..10000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(state % 4095 + 1);
        }
        let ans = max_product_no_common_bits(
            &nums);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
