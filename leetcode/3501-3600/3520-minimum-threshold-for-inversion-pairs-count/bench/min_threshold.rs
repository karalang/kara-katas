// LeetCode #3520 bench -- Rust: the star
// arm (binary search the threshold,
// Fenwick counting of the pairs with
// difference in [1, x], early stop at k)
// on 6 arrays of n = 10000 values in
// 1..=1000000000 from the LCG (seed 3520,
// two draws per value combined as
// (r1 * 32768 + r2) % 1000000000), each
// queried once with k = 12500000
// (n^2 / 8, about half the expected
// positive inversion pairs). Generation
// is inside the timed region; the queries
// dominate it. The checksum folds in each
// answer + 1.

fn fenwick_add(bit: &mut [i64], idx: usize,
        delta: i64) {
    let mut i = idx + 1;
    while i < bit.len() {
        bit[i] += delta;
        i += i & i.wrapping_neg();
    }
}

fn fenwick_sum(bit: &[i64], idx: usize) -> i64 {
    let mut total: i64 = 0;
    let mut i = idx;
    while i > 0 {
        total += bit[i];
        i -= i & i.wrapping_neg();
    }
    total
}

fn count_pairs(nums: &[i64], vals: &[i64],
        x: i64, cap: i64) -> i64 {
    let mut bit = vec![0i64; vals.len() + 2];
    let mut total: i64 = 0;
    for &v in nums {
        let lo = vals.partition_point(|&u| u < v + 1);
        let hi = vals.partition_point(|&u| u <= v + x);
        total += fenwick_sum(&bit, hi)
            - fenwick_sum(&bit, lo);
        if total >= cap {
            return total;
        }
        let idx = vals.partition_point(|&u| u < v);
        fenwick_add(&mut bit, idx, 1);
    }
    total
}

fn min_threshold(nums: &[i64], k: i64) -> i64 {
    if k < 1 || nums.len() < 2 {
        return -1;
    }
    let mut vals = nums.to_vec();
    vals.sort();
    vals.dedup();
    let mut lo: i64 = 1;
    let mut hi = vals[vals.len() - 1] - vals[0];
    if hi < 1 {
        return -1;
    }
    let mut ans: i64 = -1;
    while lo <= hi {
        let mid = lo + (hi - lo) / 2;
        if count_pairs(nums, &vals, mid, k) >= k {
            ans = mid;
            hi = mid - 1;
        } else {
            lo = mid + 1;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3520;
    let mut check: i64 = 0;
    for _a in 0..6 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..10000 {
            let r1 = next_random(&mut seed);
            let r2 = next_random(&mut seed);
            nums.push(
                1 + (r1 * 32768 + r2) % 1000000000);
        }
        let ans = min_threshold(&nums, 12500000);
        check = (check * 131 + ans + 1) % 1000000007;
    }
    println!("6 arrays: checksum {}", check);
}
