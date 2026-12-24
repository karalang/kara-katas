// LeetCode #2573 bench -- Rust: the star arm (greedy
// assignment by positive entries, verified by recomputing
// the LCP matrix) on 40 random cases from the LCG: a
// string of length 128..512 over 4 letters, its LCP
// matrix built inside the timed region, then solved.
// 4926905 matrix entries in all.

fn verify_codes(codes: &[i64], lcp: &[Vec<i64>]) -> bool {
    let n = lcp.len();
    let mut next_row = vec![0i64; n + 1];
    let mut cur_row = vec![0i64; n + 1];
    for i in (0..n).rev() {
        for j in (0..n).rev() {
            cur_row[j] = if codes[i] == codes[j] {
                1 + next_row[j + 1]
            } else {
                0
            };
            if cur_row[j] != lcp[i][j] {
                return false;
            }
        }
        std::mem::swap(&mut next_row, &mut cur_row);
    }
    true
}

fn find_the_string(lcp: &[Vec<i64>]) -> String {
    let n = lcp.len();
    if n == 0 || lcp.iter().any(|row| row.len() != n) {
        return String::new();
    }
    let mut codes = vec![-1i64; n];
    let mut next_letter = 0i64;
    for i in 0..n {
        if codes[i] < 0 {
            if next_letter >= 26 {
                return String::new();
            }
            codes[i] = next_letter;
            next_letter += 1;
        }
        for j in (i + 1)..n {
            if lcp[i][j] > 0 {
                if codes[j] >= 0 && codes[j] != codes[i] {
                    return String::new();
                }
                codes[j] = codes[i];
            }
        }
    }
    if verify_codes(&codes, lcp) {
        codes
            .iter()
            .map(|&code| (b'a' + code as u8) as char)
            .collect()
    } else {
        String::new()
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold_answer(check: i64, s: &str) -> i64 {
    let mut h = (check * 131 + s.len() as i64 + 1) % 1000000007;
    for b in s.bytes() {
        h = (h * 131 + (b - b'a') as i64 + 1) % 1000000007;
    }
    h
}

fn lcp_matrix(codes: &[i64]) -> Vec<Vec<i64>> {
    let n = codes.len();
    let mut m = vec![vec![0i64; n]; n];
    for i in (0..n).rev() {
        for j in (0..n).rev() {
            if codes[i] == codes[j] {
                let diag = if i + 1 < n && j + 1 < n {
                    m[i + 1][j + 1]
                } else {
                    0
                };
                m[i][j] = diag + 1;
            }
        }
    }
    m
}

fn main() {
    let mut seed: i64 = 2573;
    let mut check: i64 = 0;
    for _ in 0..40 {
        let n = 128 + next_random(&mut seed) % 385;
        let mut codes: Vec<i64> = Vec::new();
        for _ in 0..n {
            codes.push(next_random(&mut seed) % 4);
        }
        let got = find_the_string(&lcp_matrix(&codes));
        check = fold_answer(check, &got);
    }
    println!("40 random cases: checksum {}", check);
}
