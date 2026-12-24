// LeetCode #3428 bench -- Rust: the star arm (sort,
// then a[i] * (F[i] + F[n-1-i]) with F from a
// truncated Pascal row) on 10 arrays from the LCG,
// each 20000 values in 0..32767 with k = 70, the
// constraint maximum for k at a fifth of the
// maximum n, so the O(n k) counting is measurable.
// The checksum folds in each answer. Generation is
// inside the timed region.

fn min_max_sums(nums: &[i64], k: i64) -> i64 {
    let n = nums.len() as i64;
    if k <= 0 || n == 0 {
        return 0;
    }
    let kk = k.min(n);
    let mut a: Vec<i64> = nums.to_vec();
    a.sort();
    let mut cur: Vec<i64> = vec![0; kk as usize];
    cur[0] = 1;
    let mut f: Vec<i64> = vec![0; n as usize];
    f[0] = 1;
    for m in 0..n - 1 {
        f[(m + 1) as usize] = (2 * f[m as usize] - cur[(kk - 1) as usize]).rem_euclid(1000000007);
        for t in (1..kk).rev() {
            cur[t as usize] = (cur[t as usize] + cur[(t - 1) as usize]) % 1000000007;
        }
    }
    let mut ans: i64 = 0;
    for i in 0..n {
        let ways = f[i as usize] + f[(n - 1 - i) as usize];
        ans = (ans + a[i as usize].rem_euclid(1000000007) * ways) % 1000000007;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3428;
    let mut check: i64 = 0;
    for _q in 0..10 {
        let mut nums: Vec<i64> = Vec::new();
        for _v in 0..20000 {
            nums.push(next_random(&mut seed));
        }
        let got = min_max_sums(&nums, 70);
        check = (check * 131 + got) % 1000000007;
    }
    println!("10 queries: checksum {}", check);
}
