// LeetCode #2916: Subarrays Distinct Element Sum of Squares II -- the
// bench's Rust mirror (see counts.kara).

const MOD: i64 = 1000000007;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn bump(sum: &mut [i64], lazy: &mut [i64], node: usize, lo: i64, hi: i64, l: i64, r: i64) -> i64 {
    if r < lo || hi < l {
        return 0;
    }
    if l <= lo && hi <= r {
        let old = sum[node];
        sum[node] += hi - lo + 1;
        lazy[node] += 1;
        return old;
    }
    let mid = (lo + hi) / 2;
    let pending = lazy[node];
    if pending != 0 {
        sum[2 * node] += pending * (mid - lo + 1);
        lazy[2 * node] += pending;
        sum[2 * node + 1] += pending * (hi - mid);
        lazy[2 * node + 1] += pending;
        lazy[node] = 0;
    }
    let old = bump(sum, lazy, 2 * node, lo, mid, l, r) + bump(sum, lazy, 2 * node + 1, mid + 1, hi, l, r);
    sum[node] = sum[2 * node] + sum[2 * node + 1];
    old
}

fn sum_counts(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut sum = vec![0i64; 4 * n];
    let mut lazy = vec![0i64; 4 * n];
    let mut last = vec![-1i64; 100001];
    let mut squares = 0;
    let mut total = 0;
    for r in 0..n {
        let p = last[nums[r] as usize];
        let old = bump(&mut sum, &mut lazy, 1, 0, n as i64 - 1, p + 1, r as i64);
        squares = (squares + 2 * old + (r as i64 - p)) % MOD;
        total = (total + squares) % MOD;
        last[nums[r] as usize] = r as i64;
    }
    total
}

fn main() {
    let (count, rounds, n) = (6, 2, 100000);
    let bounds = [10i64, 1000, 100000];
    let mut seed = 2916i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for c in 0..count {
        let top = bounds[c % 3];
        cases.push((0..n).map(|_| 1 + next_random(&mut seed) % top).collect());
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in &cases {
            check = (check * 31 + sum_counts(nums) + round) % 1000000007;
        }
    }
    println!("{count} arrays of {n}, {rounds} rounds: checksum {check}");
}
