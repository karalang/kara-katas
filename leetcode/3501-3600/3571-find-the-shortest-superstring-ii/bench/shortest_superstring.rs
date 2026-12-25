// LeetCode #3571 bench -- Rust: the
// star arm (KMP automaton overlap in
// both directions, containment first)
// on 20000 pairs of length-100 strings
// over a 4-letter alphabet, generated
// in the loop from the LCG (seed 3571,
// continuing across pairs): s1's 100
// letters, then s2's, each 'a' plus a
// draw modulo 4. Generation is inside
// the timed region for every
// implementation. The checksum folds
// in every result as its length, then
// each letter's character code, every
// step folding as check = (check * 131
// + got) % 1000000007.

fn kmp_overlap(text: &[u8], pat: &[u8]) -> usize {
    let m = pat.len();
    let mut pi = vec![0usize; m];
    let mut k = 0usize;
    for i in 1..m {
        while k > 0 && pat[i] != pat[k] {
            k = pi[k - 1];
        }
        if pat[i] == pat[k] {
            k += 1;
        }
        pi[i] = k;
    }
    let mut state = 0usize;
    for &c in text {
        while state > 0 && c != pat[state] {
            state = pi[state - 1];
        }
        if c == pat[state] {
            state += 1;
        }
        if state == m {
            state = pi[state - 1];
        }
    }
    state
}

fn shortest_superstring(s1: &str, s2: &str) -> String {
    if s1.contains(s2) || s2.contains(s1) {
        return if s1.len() >= s2.len() {
            s1.to_string()
        } else {
            s2.to_string()
        };
    }
    let o12 = kmp_overlap(s1.as_bytes(), s2.as_bytes());
    let o21 = kmp_overlap(s2.as_bytes(), s1.as_bytes());
    if o12 >= o21 {
        let mut out = s1.to_string();
        out.push_str(&s2[o12..]);
        out
    } else {
        let mut out = s2.to_string();
        out.push_str(&s1[o21..]);
        out
    }
}

fn fold_check(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3571;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut s1 = String::new();
        for _i in 0..100 {
            let v = next_random(&mut seed) % 4;
            s1.push((97 + v) as u8 as char);
        }
        let mut s2 = String::new();
        for _i in 0..100 {
            let v = next_random(&mut seed) % 4;
            s2.push((97 + v) as u8 as char);
        }
        let got = shortest_superstring(&s1, &s2);
        check = fold_check(check, got.len() as i64);
        for c in got.chars() {
            check = fold_check(check, c as i64);
        }
    }
    println!("20000 cases: checksum {}", check);
}
