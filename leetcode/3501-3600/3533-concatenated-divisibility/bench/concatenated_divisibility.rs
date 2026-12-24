// LeetCode #3533 bench -- Rust: the
// star arm (subset remainder bitsets
// with greedy lexicographic
// construction) on 40 cases of n = 13
// with values in 1..=100000 and k in
// 90..=100, drawn from the LCG (seed
// 3533: the 13 values, then k, per
// case). Generation is inside the
// timed region. The checksum folds in
// each case's answer (its length, then
// each element).

fn digit_count(v: i64) -> i64 {
    let mut d: i64 = 1;
    let mut x = v;
    while x >= 10 {
        x /= 10;
        d += 1;
    }
    d
}

fn concatenated_divisibility(
    nums: &[i64],
    k: i64,
) -> Vec<i64> {
    let n = nums.len();
    if n == 0 {
        return Vec::new();
    }
    let mut vals = nums.to_vec();
    vals.sort();
    let dig: Vec<i64> =
        vals.iter().map(|&v| digit_count(v)).collect();
    let masks = 1usize << n;
    let mut total_dig = vec![0i64; masks];
    for mask in 1..masks {
        let i = mask.trailing_zeros() as usize;
        total_dig[mask] =
            total_dig[mask - (1 << i)] + dig[i];
    }
    let mut pow10: Vec<i64> = vec![1 % k];
    for _ in 0..total_dig[masks - 1] {
        pow10.push(pow10[pow10.len() - 1] * 10 % k);
    }
    let kmask: u128 = (1u128 << k) - 1;
    let mut dp = vec![0u128; masks];
    dp[0] = 1;
    for mask in 1..masks {
        let mut bits: u128 = 0;
        for i in 0..n {
            if mask >> i & 1 == 1 {
                let sub = mask - (1 << i);
                let s = (vals[i] % k)
                    * pow10[total_dig[sub] as usize]
                    % k;
                let b = dp[sub];
                bits |= ((b << s) | (b >> (k - s)))
                    & kmask;
            }
        }
        dp[mask] = bits;
    }
    let mut mask = masks - 1;
    if dp[mask] & 1 == 0 {
        return Vec::new();
    }
    let mut out: Vec<i64> = Vec::new();
    let mut r: i64 = 0;
    while mask != 0 {
        let mut prev: i64 = -1;
        for i in 0..n {
            if mask >> i & 1 == 1 && vals[i] != prev {
                prev = vals[i];
                let nr = (r * pow10[dig[i] as usize]
                    + vals[i])
                    % k;
                let sub = mask - (1 << i);
                let need = (k
                    - nr * pow10[total_dig[sub] as usize]
                        % k)
                    % k;
                if dp[sub] >> need & 1 == 1 {
                    out.push(vals[i]);
                    mask = sub;
                    r = nr;
                    break;
                }
            }
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold_answer(check: i64, answer: &[i64]) -> i64 {
    let mut c =
        (check * 131 + answer.len() as i64 + 1)
            % 1000000007;
    for &v in answer {
        c = (c * 131 + v) % 1000000007;
    }
    c
}

fn main() {
    let mut seed: i64 = 3533;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..13 {
            nums.push(
                1 + next_random(&mut seed) % 100000);
        }
        let k = 90 + next_random(&mut seed) % 11;
        check = fold_answer(
            check,
            &concatenated_divisibility(&nums, k),
        );
    }
    println!("40 cases: checksum {}", check);
}
