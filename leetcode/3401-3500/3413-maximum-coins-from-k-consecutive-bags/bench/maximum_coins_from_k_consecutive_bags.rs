// LeetCode #3413 bench -- Rust: the star arm
// (candidate starts l and r - k + 1 scored by prefix
// sums and binary search over the sorted segments) on
// 10 queries from the LCG, each 100000 non-overlapping
// segments built left to right (length 1..1000,
// c 1..1000, gap 0..999) and then reversed so the
// sort has work to do, with k = 1000000. The checksum
// folds in each answer. Generation is inside the
// timed region.

fn window_sum(
    seg: &[(i64, i64, i64)],
    pref: &[i64],
    starts: &[i64],
    ends: &[i64],
    s: i64,
    k: i64,
) -> i64 {
    let e = s + k - 1;
    let i = ends.partition_point(|&r| r < s);
    let j_plus = starts.partition_point(|&l| l <= e);
    if i >= j_plus {
        return 0;
    }
    let mut tot = pref[j_plus] - pref[i];
    if seg[i].0 < s {
        tot -= (s - seg[i].0) * seg[i].2;
    }
    let j = j_plus - 1;
    if seg[j].1 > e {
        tot -= (seg[j].1 - e) * seg[j].2;
    }
    tot
}

fn maximum_coins(coins: &[(i64, i64, i64)], k: i64) -> i64 {
    if coins.is_empty() || k <= 0 {
        return 0;
    }
    let mut seg: Vec<(i64, i64, i64)> = coins.to_vec();
    seg.sort();
    let n = seg.len();
    let mut pref = vec![0i64; n + 1];
    for i in 0..n {
        let (l, r, c) = seg[i];
        pref[i + 1] = pref[i] + (r - l + 1) * c;
    }
    let starts: Vec<i64> = seg.iter().map(|s| s.0).collect();
    let ends: Vec<i64> = seg.iter().map(|s| s.1).collect();
    let mut ans = 0;
    for i in 0..n {
        ans = ans.max(window_sum(&seg, &pref, &starts, &ends, seg[i].0, k));
        ans = ans.max(window_sum(&seg, &pref, &starts, &ends, seg[i].1 - k + 1, k));
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3413;
    let mut check: i64 = 0;
    for _ in 0..10 {
        let mut segs: Vec<(i64, i64, i64)> = Vec::new();
        let mut x = 1;
        for _i in 0..100000 {
            let len = 1 + next_random(&mut seed) % 1000;
            let c = 1 + next_random(&mut seed) % 1000;
            let gap = next_random(&mut seed) % 1000;
            segs.push((x, x + len - 1, c));
            x += len + gap;
        }
        segs.reverse();
        check = (check * 131 + maximum_coins(&segs, 1000000)) % 1000000007;
    }
    println!("10 queries: checksum {}", check);
}
