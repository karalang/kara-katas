// LeetCode #3444 bench -- Rust: the star arm
// (subset lcm costs, bitmask DP over covered-target
// masks, one element at a time, in-place in
// decreasing-popcount mask order) on 40 random
// cases from the LCG: 1500..2500 elements of
// 1..10000 and 4 targets of 1000..10000. The
// checksum folds in each case's answer. Generation
// is inside the timed region.

const INF: i64 = 1000000000;

fn gcd(a: i64, b: i64) -> i64 {
    let mut x = a;
    let mut y = b;
    while y != 0 {
        let r = x % y;
        x = y;
        y = r;
    }
    x
}

fn minimum_increments(nums: &[i64], target: &[i64]) -> i64 {
    let m = target.len();
    let bound: i64 = target.iter().map(|t| t - 1).sum();
    let biggest: i64 = *nums.iter().max().unwrap();
    let limit = bound + biggest + 1;
    let mut lcms: Vec<i64> = vec![1; 1 << m];
    for mask in 1..1 << m {
        let mut l: i64 = 1;
        let mut capped = false;
        for j in 0..m {
            if mask >> j & 1 == 1 {
                let t = target[j];
                let q = l / gcd(l, t);
                if q > limit / t {
                    capped = true;
                } else {
                    l = q * t;
                }
            }
        }
        lcms[mask] = if capped { limit + 1 } else { l };
    }
    let full = (1 << m) - 1;
    let mut order: Vec<usize> = (0..=full).collect();
    order.sort_by_key(|mask| std::cmp::Reverse(mask.count_ones()));
    let mut dp: Vec<i64> = vec![INF; full + 1];
    dp[0] = 0;
    for &x in nums {
        if dp[full] == 0 {
            break;
        }
        let mut costs: Vec<i64> = vec![INF; full + 1];
        for mask in 1..=full {
            let l = lcms[mask];
            if x == 0 {
                costs[mask] = 0;
            } else if l <= limit {
                costs[mask] = (l - x % l) % l;
            }
        }
        for &mask in &order {
            let base = dp[mask];
            if base < INF {
                let rem = full ^ mask;
                let mut sub = rem;
                while sub != 0 {
                    let c = costs[sub];
                    if c < INF && base + c < dp[mask | sub] {
                        dp[mask | sub] = base + c;
                    }
                    sub = (sub - 1) & rem;
                }
            }
        }
    }
    dp[full]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3444;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let n = 1500 + next_random(&mut seed) % 1001;
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..n {
            nums.push(1 + next_random(&mut seed) % 10000);
        }
        let mut target: Vec<i64> = Vec::new();
        for _j in 0..4 {
            target.push(1000 + next_random(&mut seed) % 9001);
        }
        check = (check * 131 + minimum_increments(&nums, &target)) % 1000000007;
    }
    println!("40 queries: checksum {}", check);
}
