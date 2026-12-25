// LeetCode #3563 bench -- Rust: the
// star arm (deletable-interval table
// plus suffix DP) on 40 random
// strings of length 250 (the
// constraint maximum) over 'a'..'z'
// generated in the loop from the LCG
// (seed 3563): 250 letters per case,
// each draw % 26. Generation is
// inside the timed region; per case
// the deletable table scans a partner
// for each of ~31k even-length
// intervals, so the table dominates.
// The checksum folds in every answer
// as check = (check * 131 + length)
// % 1000000007, then per letter
// check = (check * 131 + (letter -
// 'a' + 1)) % 1000000007.

fn consecutive(x: i64, y: i64) -> bool {
    let d = (x - y).abs();
    d == 1 || d == 25
}

fn lexicographically_smallest_string(
        s: &str) -> String {
    let b = s.as_bytes();
    let n = b.len();
    let mut vals: Vec<i64> = Vec::new();
    for i in 0..n {
        vals.push((b[i] - b'a') as i64);
    }
    let w = n + 1;
    let mut dele: Vec<bool> = vec![false; w * w];
    for i in 0..w {
        dele[i * w + i] = true;
    }
    let mut len = 2;
    while len <= n {
        for i in 0..(n - len + 1) {
            let j = i + len;
            let mut k = i + 1;
            while k < j {
                if dele[(i + 1) * w + k]
                        && dele[(k + 1) * w + j]
                        && consecutive(
                            vals[i], vals[k]) {
                    dele[i * w + j] = true;
                    break;
                }
                k += 2;
            }
        }
        len += 2;
    }
    let mut best: Vec<String> =
        vec![String::new(); w];
    for i in (0..n).rev() {
        let mut cur =
            format!("{}{}", b[i] as char, best[i + 1]);
        let mut j = i + 2;
        while j <= n {
            if dele[i * w + j] && best[j] < cur {
                cur = best[j].clone();
            }
            j += 2;
        }
        best[i] = cur;
    }
    best[0].clone()
}

fn fold_check(check: i64, got: &str) -> i64 {
    let mut check =
        (check * 131 + got.len() as i64)
            % 1000000007;
    for b in got.bytes() {
        check = (check * 131
            + (b - b'a' + 1) as i64) % 1000000007;
    }
    check
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3563;
    let mut check: i64 = 0;
    for _case in 0..40 {
        let mut s = String::new();
        for _i in 0..250 {
            s.push((b'a'
                + (next_random(&mut seed) % 26)
                    as u8) as char);
        }
        check = fold_check(check,
            &lexicographically_smallest_string(&s));
    }
    println!("40 cases: checksum {}", check);
}
