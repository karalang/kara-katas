// LeetCode #2557 bench -- Rust: the star arm (binary search on the
// threshold against sorted banned prefix sums) on 20
// random cases from the LCG: 1..32768 banned values in
// [1, 10^9] each, n = 10^9, and a max_sum of 10^9..10^15
// in steps of 10^9, so the sort of the banned list is the
// work and the answer runs into the tens of millions.

fn max_count(banned: &[i64], n: i64, max_sum: i64) -> i64 {
    if n <= 0 || max_sum <= 0 {
        return 0;
    }
    let mut barred: Vec<i64> = banned
        .iter()
        .copied()
        .filter(|&b| b >= 1 && b <= n)
        .collect();
    barred.sort_unstable();
    barred.dedup();
    let prefix: Vec<i64> = barred
        .iter()
        .scan(0i64, |s, &b| {
            *s += b;
            Some(*s)
        })
        .collect();
    let mut lo = 0i64;
    let mut hi = n;
    while lo < hi {
        let mid = lo + (hi - lo + 1) / 2;
        let k = barred.partition_point(|&b| b <= mid);
        let banned_sum = if k == 0 { 0 } else { prefix[k - 1] };
        if mid * (mid + 1) / 2 - banned_sum <= max_sum {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    lo - barred.partition_point(|&b| b <= lo) as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide_random(seed: &mut i64) -> i64 {
    next_random(seed) * 32768 + next_random(seed)
}

fn main() {
    let mut seed: i64 = 2557;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let blen = 1 + next_random(&mut seed) % 100000;
        let mut banned: Vec<i64> = Vec::new();
        for _ in 0..blen {
            banned.push(1 + wide_random(&mut seed) % 1000000000);
        }
        let max_sum = (wide_random(&mut seed) % 1000000 + 1) * 1000000000;
        let got = max_count(&banned, 1000000000, max_sum);
        check = (check * 131 + got) % 1000000007;
    }
    println!("20 random cases: checksum {}", check);
}
