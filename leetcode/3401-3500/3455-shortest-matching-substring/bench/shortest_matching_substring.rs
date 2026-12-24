// LeetCode #3455 bench -- Rust: the star arm (split p into
// three parts, KMP occurrence lists, nearest-combine by
// partition_point) on 500 random cases from the LCG: s of
// 8000..12000 letters over a..d, pattern parts of 2..5 letters
// over a..d. The checksum folds in each case's answer.

fn occurrences(h: &[u8], pat: &[u8]) -> Vec<i64> {
    let n = h.len();
    let m = pat.len();
    if m == 0 {
        return (0..=n as i64).collect();
    }
    if m > n {
        return Vec::new();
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
    let mut out: Vec<i64> = Vec::new();
    let mut j = 0usize;
    let mut i2 = 0usize;
    while i2 < n {
        if h[i2] == pat[j] {
            i2 += 1;
            j += 1;
            if j == m {
                out.push((i2 - m) as i64);
                j = lps[j - 1];
            }
        } else if j > 0 {
            j = lps[j - 1];
        } else {
            i2 += 1;
        }
    }
    out
}

fn shortest_matching_substring(s: &str, p: &str) -> i64 {
    let parts: Vec<&str> = p.split('*').collect();
    let h = s.as_bytes();
    let oa = occurrences(h, parts[0].as_bytes());
    let ob = occurrences(h, parts[1].as_bytes());
    let oc = occurrences(h, parts[2].as_bytes());
    let la = parts[0].len() as i64;
    let lb = parts[1].len() as i64;
    let lc = parts[2].len() as i64;
    let mut best: i64 = -1;
    for &a in &oa {
        let bi = ob.partition_point(|&x| x < a + la);
        if bi >= ob.len() {
            continue;
        }
        let b = ob[bi];
        let ci = oc.partition_point(|&x| x < b + lb);
        if ci >= oc.len() {
            continue;
        }
        let cand = oc[ci] + lc - a;
        if best == -1 || cand < best {
            best = cand;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let letters: Vec<char> = "abcd".chars().collect();
    let mut seed: i64 = 3455;
    let mut check: i64 = 0;
    for _ in 0..500 {
        let n = 8000 + next_random(&mut seed) % 4001;
        let mut s = String::new();
        for _ in 0..n {
            s.push(letters[(next_random(&mut seed) % 4) as usize]);
        }
        let mut p = String::new();
        for part in 0..3 {
            if part > 0 {
                p.push('*');
            }
            let plen = 2 + next_random(&mut seed) % 4;
            for _ in 0..plen {
                p.push(letters[(next_random(&mut seed) % 4) as usize]);
            }
        }
        check = (check * 131 + shortest_matching_substring(&s, &p)) % 1000000007;
    }
    println!("500 random cases: checksum {}", check);
}
