// Bench for LeetCode #3685: the star arm on
// 64 cases generated in the loop. The LCG
// seeded 3685 -- state = (state * 1103515245
// + 12345) % 2147483648 -- continues across
// cases, and each case is 200 elements, each
// element state % 200 + 1 after one LCG step,
// so values span 1..200. Each case answers
// all 200 caps for k = 500 by sorting once
// and sweeping the cap upward with an
// incremental subset-sum table over the
// elements below the cap plus a residue check
// over the capped count, and every output
// entry folds into the sink as 1 for true and
// 0 for false, check = (check * 131 + x) %
// 1000000007. Generation is inside the timed
// region for every implementation. Prints "64
// cases: checksum N".
//

fn subsequence_capping(nums: &[i64],
        k: i64) -> Vec<bool> {
    let n = nums.len() as i64;
    let mut vals = nums.to_vec();
    vals.sort();
    let mut dp = vec![false; (k + 1) as usize];
    dp[0] = true;
    let mut out = Vec::new();
    let mut p: i64 = 0;
    for x in 1..n + 1 {
        while p < n && vals[p as usize] < x {
            let v = vals[p as usize];
            if v >= 1 && v <= k {
                let mut s = k;
                while s >= v {
                    if dp[(s - v) as usize] {
                        dp[s as usize] = true;
                    }
                    s -= 1;
                }
            }
            p += 1;
        }
        let capped = n - p;
        let mut ans = false;
        let mut t: i64 = 0;
        while t <= capped && t * x <= k {
            if dp[(k - t * x) as usize] {
                ans = true;
            }
            t += 1;
        }
        out.push(ans);
    }
    out
}

fn main() {
    let mut state: i64 = 3685;
    let mut check: i64 = 0;
    for _case in 0..64 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..200 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(state % 200 + 1);
        }
        let out = subsequence_capping(&nums, 500);
        for b in out.iter() {
            if *b {
                check = (check * 131 + 1)
                    % 1000000007;
            } else {
                check = (check * 131)
                    % 1000000007;
            }
        }
    }
    println!("64 cases: checksum {}", check);
}
