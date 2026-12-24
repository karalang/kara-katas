// LeetCode #3511 bench -- Rust: the star arm
// (prefix sums via scan, collect bad
// length-3/4/5 windows as (right, left)
// intervals, sort, greedy right-end hitting)
// on 20 random cases of 100000 values in
// -1000000000..=1000000000 from the LCG (seed
// 3511; each value combining two LCG outputs).
// Generation is inside the timed region. The
// checksum folds in every answer.

fn make_positive(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    let mut pref: Vec<i64> = vec![0];
    pref.extend(nums.iter().scan(0i64, |s, &x| {
        *s += x;
        Some(*s)
    }));
    let mut bad: Vec<(i64, i64)> = Vec::new();
    for len in [3i64, 4, 5] {
        if len <= n {
            for start in 0..n - len + 1 {
                let s = start as usize;
                let l = len as usize;
                if pref[s + l] - pref[s] <= 0 {
                    bad.push((start + len - 1, start));
                }
            }
        }
    }
    bad.sort();
    let mut ops: i64 = 0;
    let mut last: i64 = -1;
    for &(right, left) in bad.iter() {
        if last < left {
            ops += 1;
            last = right;
        }
    }
    ops
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn next_big(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    let lo = next_random(seed);
    (hi * 32768 + lo) % 2000000001 - 1000000000
}

fn main() {
    let mut seed: i64 = 3511;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let nums: Vec<i64> = (0..100000)
            .map(|_| next_big(&mut seed))
            .collect();
        check = (check * 131 + make_positive(&nums))
            % 1000000007;
    }
    println!("20 random cases: checksum {}", check);
}
