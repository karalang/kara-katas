// LeetCode #3473 bench -- Rust: the star arm (rolling
// DP over prefix sums, one layer per subarray, a
// running maximum of prev[p] - prefix[p]) on 10 random
// arrays of n = 20000 from the LCG, values in -10..10,
// scaled beyond the n <= 2000 constraint so the work
// is measurable, with k = 10 and m cycling 1, 2, 3 by
// case index. The checksum folds in each answer,
// negative answers folded back into range.

fn max_sum(nums: &[i64], k: i64, m: i64) -> i64 {
    let n = nums.len() as i64;
    let mut prefix: Vec<i64> = vec![0; (n + 1) as usize];
    for i in 0..n as usize {
        prefix[i + 1] = prefix[i] + nums[i];
    }
    let neg: i64 = -1000000000000000;
    let mut prev: Vec<i64> = vec![0; (n + 1) as usize];
    for _t in 1..k + 1 {
        let mut cur: Vec<i64> = vec![neg; (n + 1) as usize];
        let mut best = neg;
        for i in 0..=n {
            if i >= m && prev[(i - m) as usize] > neg / 2 {
                best = best.max(prev[(i - m) as usize] - prefix[(i - m) as usize]);
            }
            if best > neg / 2 {
                cur[i as usize] = prefix[i as usize] + best;
            }
            if i > 0 {
                cur[i as usize] = cur[i as usize].max(cur[(i - 1) as usize]);
            }
        }
        prev = cur;
    }
    prev[n as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3473;
    let mut check: i64 = 0;
    for c in 0..10 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            nums.push(next_random(&mut seed) % 21 - 10);
        }
        let got = max_sum(&nums, 10, 1 + c % 3);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    println!("10 random cases: checksum {}", check);
}
