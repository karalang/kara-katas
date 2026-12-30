// Bench for LeetCode #3721: the star
// arm on 20 cases generated in the
// loop, each 10000 values in 1..100000
// from the LCG seeded 3721 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case
// sweeps the right end over a lazy
// segment tree on the left ends,
// applying the last-occurrence range
// add (+1 odd, -1 even on prev < l <= r)
// and finding the earliest zero
// balance; generation is inside the
// timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "20 cases: checksum N".
//
use std::collections::HashMap;

fn seg_apply(node: usize, delta: i64,
        mn: &mut [i64], mx: &mut [i64],
        lz: &mut [i64]) {
    mn[node] += delta;
    mx[node] += delta;
    lz[node] += delta;
}

fn seg_push(node: usize, mn: &mut [i64],
        mx: &mut [i64], lz: &mut [i64]) {
    if lz[node] != 0 {
        seg_apply(node * 2, lz[node],
            mn, mx, lz);
        seg_apply(node * 2 + 1, lz[node],
            mn, mx, lz);
        lz[node] = 0;
    }
}

fn seg_add(node: usize, nl: i64, nr: i64,
        ql: i64, qr: i64, delta: i64,
        mn: &mut [i64], mx: &mut [i64],
        lz: &mut [i64]) {
    if qr < nl || nr < ql {
        return;
    }
    if ql <= nl && nr <= qr {
        seg_apply(node, delta, mn, mx, lz);
        return;
    }
    seg_push(node, mn, mx, lz);
    let mid = (nl + nr) / 2;
    seg_add(node * 2, nl, mid, ql, qr,
        delta, mn, mx, lz);
    seg_add(node * 2 + 1, mid + 1, nr,
        ql, qr, delta, mn, mx, lz);
    mn[node] = mn[node * 2]
        .min(mn[node * 2 + 1]);
    mx[node] = mx[node * 2]
        .max(mx[node * 2 + 1]);
}

fn seg_find(node: usize, nl: i64, nr: i64,
        ql: i64, qr: i64, mn: &mut [i64],
        mx: &mut [i64], lz: &mut [i64])
        -> i64 {
    if qr < nl || nr < ql
            || mn[node] > 0 || mx[node] < 0 {
        return -1;
    }
    if nl == nr {
        return nl;
    }
    seg_push(node, mn, mx, lz);
    let mid = (nl + nr) / 2;
    let left = seg_find(node * 2, nl, mid,
        ql, qr, mn, mx, lz);
    if left != -1 {
        return left;
    }
    seg_find(node * 2 + 1, mid + 1, nr,
        ql, qr, mn, mx, lz)
}

fn longest_balanced_subarray(
        nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    if n == 0 {
        return 0;
    }
    let size = (4 * n + 4) as usize;
    let mut mn = vec![0i64; size];
    let mut mx = vec![0i64; size];
    let mut lz = vec![0i64; size];
    let mut last: HashMap<i64, i64> =
        HashMap::new();
    let mut ans: i64 = 0;
    for r in 0..n {
        let x = nums[r as usize];
        let prev = *last.get(&x).unwrap_or(&-1);
        let delta = if x % 2 != 0 { 1 } else { -1 };
        seg_add(1, 0, n - 1, prev + 1, r,
            delta, &mut mn, &mut mx, &mut lz);
        last.insert(x, r);
        let l = seg_find(1, 0, n - 1, 0, r,
            &mut mn, &mut mx, &mut lz);
        if l != -1 && r - l + 1 > ans {
            ans = r - l + 1;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3721;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..10000 {
            nums.push(
                1 + next_random(&mut seed)
                    % 100000);
        }
        check = (check * 131
            + longest_balanced_subarray(
                &nums)) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
