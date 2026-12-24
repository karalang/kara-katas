// LeetCode #3407 bench -- Rust: the star arm (split p at
// its one star, KMP-scan s for the earliest prefix
// occurrence, then KMP-scan the remainder for the suffix)
// on 300 random cases from the LCG: s of 8000..12000
// letters over a..d, pattern parts of 6..9 letters over
// a..d -- long enough that the prefix often never occurs
// and the first scan runs the whole string. The checksum
// folds in each case's answer as 1 or 0.

fn kmp_end(h: &[u8], start: usize, pat: &[u8]) -> i64 {
    let n = h.len();
    let m = pat.len();
    if m == 0 {
        return start as i64;
    }
    let mut lps = vec![0usize; m];
    let mut len = 0usize;
    let mut i = 1usize;
    while i < m {
        if pat[i] == pat[len] {
            len += 1;
            lps[i] = len;
            i += 1;
        } else if len > 0 {
            len = lps[len - 1];
        } else {
            i += 1;
        }
    }
    let mut j = 0usize;
    let mut i2 = start;
    while i2 < n {
        if h[i2] == pat[j] {
            i2 += 1;
            j += 1;
            if j == m {
                return i2 as i64;
            }
        } else if j > 0 {
            j = lps[j - 1];
        } else {
            i2 += 1;
        }
    }
    -1
}

fn has_match(s: &str, p: &str) -> bool {
    let (pre, suf) = p.split_once('*').unwrap();
    let h = s.as_bytes();
    let end = kmp_end(h, 0, pre.as_bytes());
    if end == -1 {
        return false;
    }
    kmp_end(h, end as usize, suf.as_bytes()) != -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let letters: Vec<char> = "abcd".chars().collect();
    let mut seed: i64 = 3407;
    let mut check: i64 = 0;
    for _ in 0..300 {
        let n = 8000 + next_random(&mut seed) % 4001;
        let mut s = String::new();
        for _i in 0..n {
            s.push(letters[(next_random(&mut seed) % 4) as usize]);
        }
        let pre_len = 6 + next_random(&mut seed) % 4;
        let mut p = String::new();
        for _i in 0..pre_len {
            p.push(letters[(next_random(&mut seed) % 4) as usize]);
        }
        p.push('*');
        let suf_len = 6 + next_random(&mut seed) % 4;
        for _i in 0..suf_len {
            p.push(letters[(next_random(&mut seed) % 4) as usize]);
        }
        check = (check * 131 + has_match(&s, &p) as i64) % 1000000007;
    }
    println!("300 random cases: checksum {}", check);
}
