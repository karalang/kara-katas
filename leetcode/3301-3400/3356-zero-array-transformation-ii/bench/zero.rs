// LeetCode #3356 -- the bench in Rust, the ★ arm: a binary search on the
// number of queries used, each guess checked with a difference array of
// the first k queries' values; -1 when all of them fall short.

fn covered(nums: &Vec<i64>, queries: &Vec<Vec<i64>>, k: usize) -> bool {
    let n = nums.len();
    let mut delta = vec![0i64; n + 1];
    for q in queries.iter().take(k) {
        delta[q[0] as usize] += q[2];
        delta[q[1] as usize + 1] -= q[2];
    }
    let mut reach = 0;
    for i in 0..n {
        reach += delta[i];
        if reach < nums[i] {
            return false;
        }
    }
    true
}

fn min_zero_array(nums: &Vec<i64>, queries: &Vec<Vec<i64>>) -> i64 {
    if !covered(nums, queries, queries.len()) {
        return -1;
    }
    let mut lo = 0;
    let mut hi = queries.len();
    while lo < hi {
        let mid = (lo + hi) / 2;
        if covered(nums, queries, mid) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 10^5 random ranges of values 1 to 5 over 10^5 places, the
    // constraints' most, drawn once; then 24 rounds, the r-th with the
    // values the reach of the first 4000 * r ranges, less one at every
    // other place
    let mut seed: i64 = 3356;
    let n: i64 = 100000;
    let mut queries: Vec<Vec<i64>> = Vec::new();
    for _ in 0..n {
        let a = next_random(&mut seed) % n;
        let b = next_random(&mut seed) % n;
        let v = 1 + next_random(&mut seed) % 5;
        queries.push(vec![a.min(b), a.max(b), v]);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 1..25i64 {
        let mut delta = vec![0i64; n as usize + 1];
        for q in queries.iter().take(4000 * r as usize) {
            delta[q[0] as usize] += q[2];
            delta[q[1] as usize + 1] -= q[2];
        }
        let mut nums: Vec<i64> = Vec::new();
        let mut reach = 0;
        for i in 0..n {
            reach += delta[i as usize];
            nums.push(0.max(reach - (i + r) % 2));
        }
        let got = min_zero_array(&nums, &queries);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    println!("24 rounds over 100000 ranges: sum {}, checksum {}", total, check);
}
