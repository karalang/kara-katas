// Bench for LeetCode #3722: the star
// arm on 300 cases generated in the
// loop, each 1000 values in -10..10,
// then m in 1..3 and k in 1..20, from
// the LCG seeded 3722 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case
// runs the prefix-sum DP over segment
// count with a running best of
// prev[s] - prefix[s]; generation is
// inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "300 cases: checksum N".
//
fn sum_of_k_subarrays(
        nums: &[i64], k: i64, m: i64)
        -> i64 {
    let n = nums.len();
    let neg: i64 = -400000000000000;
    let mut prefix = vec![0i64; n + 1];
    for i in 0..n {
        prefix[i + 1] = prefix[i] + nums[i];
    }
    let mut prev = vec![0i64; n + 1];
    for _t in 0..k {
        let mut cur = vec![neg; n + 1];
        let mut best = neg;
        for i in 0..n + 1 {
            if i >= m as usize {
                let s = i - m as usize;
                if prev[s] != neg {
                    let cand =
                        prev[s] - prefix[s];
                    if cand > best {
                        best = cand;
                    }
                }
            }
            if i > 0 {
                cur[i] = cur[i - 1];
            }
            if best != neg {
                let cand = prefix[i] + best;
                if cand > cur[i] {
                    cur[i] = cand;
                }
            }
        }
        prev = cur;
    }
    prev[n]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3722;
    let mut check: i64 = 0;
    for _case in 0..300 {
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..1000 {
            nums.push(
                next_random(&mut seed) % 21
                    - 10);
        }
        let m = 1 + next_random(&mut seed) % 3;
        let k = 1 + next_random(&mut seed) % 20;
        check = ((check * 131
            + sum_of_k_subarrays(
                &nums, k, m)) % 1000000007
            + 1000000007) % 1000000007;
    }
    println!("300 cases: checksum {}", check);
}
