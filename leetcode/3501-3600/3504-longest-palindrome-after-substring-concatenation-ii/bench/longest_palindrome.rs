// LeetCode #3504 bench -- Rust: the star arm
// (Manacher start/end tables plus the two-row
// matching DP) on 150 random string pairs of
// length 300 over 'a'..'d' from the LCG (seed
// 3504: the 300 letters of s, then the 300 of
// t, per case). Generation is inside the timed
// region. The checksum folds in every answer.

// starts[p] = length of the longest palindrome
// in b starting at p (starts[n] = 0), from
// Manacher's odd/even radii, bucketed by left
// edge and swept with a running maximum center.
fn pal_starts(b: &[u8]) -> Vec<i64> {
    let n = b.len() as i64;
    let at = |i: i64| b[i as usize];
    let mut d1 = vec![0i64; n as usize];
    let (mut l, mut r) = (0i64, -1i64);
    for i in 0..n {
        let mut k = if i > r { 1 } else { d1[(l + r - i) as usize].min(r - i + 1) };
        while i - k >= 0 && i + k < n && at(i - k) == at(i + k) {
            k += 1;
        }
        d1[i as usize] = k;
        if i + k - 1 > r {
            l = i - k + 1;
            r = i + k - 1;
        }
    }
    let mut d2 = vec![0i64; n as usize];
    let (mut l, mut r) = (0i64, -1i64);
    for i in 0..n {
        let mut k = if i > r { 0 } else { d2[(l + r - i + 1) as usize].min(r - i + 1) };
        while i - k - 1 >= 0 && i + k < n && at(i - k - 1) == at(i + k) {
            k += 1;
        }
        d2[i as usize] = k;
        if i + k - 1 > r {
            l = i - k;
            r = i + k - 1;
        }
    }
    let mut odd_at = vec![-1i64; n as usize];
    let mut even_at = vec![-1i64; n as usize];
    for c in 0..n {
        let lo = c - d1[c as usize] + 1;
        if c > odd_at[lo as usize] {
            odd_at[lo as usize] = c;
        }
        let le = c - d2[c as usize];
        if c > even_at[le as usize] {
            even_at[le as usize] = c;
        }
    }
    let mut starts = vec![0i64; (n + 1) as usize];
    let (mut mo, mut me) = (-1i64, -1i64);
    for p in 0..n {
        mo = mo.max(odd_at[p as usize]);
        me = me.max(even_at[p as usize]);
        let odd = 2 * (mo - p) + 1;
        let even = if me > p { 2 * (me - p) } else { 0 };
        starts[p as usize] = odd.max(even);
    }
    starts
}

fn longest_palindrome(sb: &[u8], tb: &[u8]) -> i64 {
    let n = sb.len() as i64;
    let m = tb.len() as i64;
    let starts = pal_starts(sb);
    let rev_t: Vec<u8> = tb.iter().rev().copied().collect();
    let rev_starts = pal_starts(&rev_t);
    let mut ends = vec![0i64; (m + 1) as usize];
    for j in 0..m + 1 {
        ends[j as usize] = rev_starts[(m - j) as usize];
    }
    let mut best = 0i64;
    let mut prev = vec![0i64; (m + 1) as usize];
    let mut i = n;
    while i >= 0 {
        let mut cur = vec![0i64; (m + 1) as usize];
        for j in 0..m + 1 {
            let k = if i < n && j > 0 && sb[i as usize] == tb[(j - 1) as usize] {
                prev[(j - 1) as usize] + 1
            } else {
                0
            };
            cur[j as usize] = k;
            let middle = starts[(i + k) as usize].max(ends[(j - k) as usize]);
            best = best.max(2 * k + middle);
        }
        prev = cur;
        i -= 1;
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3504;
    let mut check: i64 = 0;
    for _case in 0..150 {
        let s: Vec<u8> = (0..300)
            .map(|_| b'a' + (next_random(&mut seed) % 4) as u8)
            .collect();
        let t: Vec<u8> = (0..300)
            .map(|_| b'a' + (next_random(&mut seed) % 4) as u8)
            .collect();
        check = (check * 131 + longest_palindrome(&s, &t)) % 1000000007;
    }
    println!("150 random cases: checksum {}", check);
}
