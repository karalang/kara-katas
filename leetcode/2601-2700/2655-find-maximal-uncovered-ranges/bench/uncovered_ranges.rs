// LeetCode #2655 bench -- Rust: the star arm (sort the
// ranges, sweep once keeping the rightmost covered cell)
// on 24 random cases from the LCG at seed 2655, each
// with n = 1000000 and 100000 ranges whose left end is
// drawn over the whole line and whose length is 0..999,
// clamped at n - 1; each case folds n, the range count,
// the answer's length and every answer endpoint into
// the checksum.

fn find_maximal_uncovered_ranges(n: i64, ranges: &[[i64; 2]]) -> Vec<[i64; 2]> {
    let mut sorted: Vec<[i64; 2]> = ranges.to_vec();
    sorted.sort();
    let mut out: Vec<[i64; 2]> = Vec::new();
    let mut last: i64 = -1;
    for r in &sorted {
        if last + 1 < r[0] {
            out.push([last + 1, r[0] - 1]);
        }
        last = last.max(r[1]);
    }
    if last + 1 < n {
        out.push([last + 1, n - 1]);
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn main() {
    let mut seed: i64 = 2655;
    let mut check: i64 = 0;
    for _ in 0..24 {
        let mut ranges: Vec<[i64; 2]> = Vec::new();
        for _ in 0..100000 {
            let l = next_random(&mut seed) % 1000000;
            let r = (l + next_random(&mut seed) % 1000).min(999999);
            ranges.push([l, r]);
        }
        let ans = find_maximal_uncovered_ranges(1000000, &ranges);
        check = fold(fold(fold(check, 1000000), 100000), ans.len() as i64);
        for r in &ans {
            check = fold(fold(check, r[0]), r[1]);
        }
    }
    println!("24 random cases: checksum {}", check);
}
