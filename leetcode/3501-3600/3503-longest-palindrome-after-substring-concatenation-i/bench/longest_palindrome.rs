// LeetCode #3503 bench -- Rust: the star arm
// (palindrome bounds by centre expansion plus
// the match-run DP, combined at every boundary)
// on 10000 random string pairs of length 30
// (the constraint maximum) over a..d from the
// LCG (seed 3503). Generation is inside the
// timed region. The checksum folds in every
// answer.

// For each boundary, the longest palindromic
// substring starting there and the longest
// ending there (0 for the empty substring).
fn pal_bounds(b: &[u8]) -> (Vec<i64>, Vec<i64>) {
    let n = b.len() as i64;
    let mut start = vec![0i64; (n + 1) as usize];
    let mut end = vec![0i64; (n + 1) as usize];
    for center in 0..n {
        let mut lo = center;
        let mut hi = center;
        while lo >= 0 && hi < n && b[lo as usize] == b[hi as usize] {
            let len = hi - lo + 1;
            if len > start[lo as usize] {
                start[lo as usize] = len;
            }
            if len > end[(hi + 1) as usize] {
                end[(hi + 1) as usize] = len;
            }
            lo -= 1;
            hi += 1;
        }
        let mut lo = center - 1;
        let mut hi = center;
        while lo >= 0 && hi < n && b[lo as usize] == b[hi as usize] {
            let len = hi - lo + 1;
            if len > start[lo as usize] {
                start[lo as usize] = len;
            }
            if len > end[(hi + 1) as usize] {
                end[(hi + 1) as usize] = len;
            }
            lo -= 1;
            hi += 1;
        }
    }
    (start, end)
}

fn longest_palindrome(s: &[u8], t: &[u8]) -> i64 {
    let n = s.len();
    let m = t.len();
    let (s_start, _s_end) = pal_bounds(s);
    let (_t_start, t_end) = pal_bounds(t);
    // run[i][j]: how far s backwards from i
    // matches t forwards from j.
    let mut run = vec![vec![0i64; m]; n];
    for i in 0..n {
        for j in 0..m {
            if s[i] == t[j] {
                let mut v = 1;
                if i > 0 && j + 1 < m {
                    v += run[i - 1][j + 1];
                }
                run[i][j] = v;
            }
        }
    }
    let mut ans = 0;
    for q in 0..m + 1 {
        let mut best_a = 0;
        if q < m {
            for i in 0..n {
                best_a = best_a.max(run[i][q]);
            }
        }
        ans = ans.max(t_end[q] + 2 * best_a);
    }
    for p in 0..n + 1 {
        let mut best_b = 0;
        if p > 0 {
            for j in 0..m {
                best_b = best_b.max(run[p - 1][j]);
            }
        }
        ans = ans.max(s_start[p] + 2 * best_b);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3503;
    let mut check: i64 = 0;
    for _case in 0..10000 {
        let s: Vec<u8> = (0..30)
            .map(|_| b'a' + (next_random(&mut seed) % 4) as u8)
            .collect();
        let t: Vec<u8> = (0..30)
            .map(|_| b'a' + (next_random(&mut seed) % 4) as u8)
            .collect();
        check = (check * 131 + longest_palindrome(&s, &t)) % 1000000007;
    }
    println!("10000 random cases: checksum {}", check);
}
