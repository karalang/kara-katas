// Bench for LeetCode #3734: the star
// arm on 2000 cases generated in the
// loop, each an s built as a drawn half
// of 150 letters over 'a'..'z' plus its
// reverse (length 300, always
// palindromic-permutable, so the arm
// does its full match/pivot work rather
// than exiting on odd counts) and then a
// target of 300 letters over 'a'..'z',
// from the LCG seeded 3734 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Generation
// is inside the timed region for every
// implementation. The sink folds each
// answer string with fold_str
// (fold(check, len), then fold(acc, code)
// per character, fold(c, v) = (c * 131 +
// v) % 1000000007) and prints "2000
// cases: checksum N".

fn build_palindrome(half: &[u8],
        mid_code: i64) -> Vec<u8> {
    let mut out: Vec<u8> = Vec::new();
    for ch in half.iter() {
        out.push(*ch);
    }
    if mid_code >= 0 {
        out.push(b'a' + mid_code as u8);
    }
    for back in 0..half.len() {
        out.push(half[half.len() - 1 - back]);
    }
    out
}

fn smallest_palindromic_permutation_greater(
        s: &[u8], target: &[u8]) -> Vec<u8> {
    let mut counts = [0i64; 26];
    for ch in s.iter() {
        counts[(*ch - b'a') as usize] += 1;
    }
    let mut odd: i64 = 0;
    let mut mid_code: i64 = -1;
    for c in 0..26 {
        if counts[c] % 2 == 1 {
            odd += 1;
            mid_code = c as i64;
        }
    }
    if odd > 1 {
        return Vec::new();
    }
    let mut half = [0i64; 26];
    for c in 0..26 {
        half[c] = counts[c] / 2;
    }
    let m = s.len() / 2;
    let mut pref: Vec<u8> = Vec::new();
    let mut pref_counts = [0i64; 26];
    for i in 0..m {
        pref.push(target[i]);
        pref_counts[(target[i] - b'a')
            as usize] += 1;
    }
    let mut match_ok = true;
    for c in 0..26 {
        if pref_counts[c] != half[c] {
            match_ok = false;
        }
    }
    if match_ok {
        let cand =
            build_palindrome(&pref, mid_code);
        if cand.as_slice() > target {
            return cand;
        }
    }
    let mut rest = half;
    let mut best_pos: i64 = -1;
    let mut best_char: usize = 0;
    for i in 0..m {
        let t = (target[i] - b'a') as usize;
        let mut c = t + 1;
        while c < 26 && rest[c] == 0 {
            c += 1;
        }
        if c < 26 {
            best_pos = i as i64;
            best_char = c;
        }
        if rest[t] == 0 {
            break;
        }
        rest[t] -= 1;
    }
    if best_pos < 0 {
        return Vec::new();
    }
    let pivot = best_pos as usize;
    let mut suffix = half;
    for i in 0..pivot {
        suffix[(target[i] - b'a') as usize]
            -= 1;
    }
    suffix[best_char] -= 1;
    let mut h: Vec<u8> = Vec::new();
    for i in 0..pivot {
        h.push(target[i]);
    }
    h.push(b'a' + best_char as u8);
    for c in 0..26 {
        for _t in 0..suffix[c] {
            h.push(b'a' + c as u8);
        }
    }
    build_palindrome(&h, mid_code)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn gen_string(len: usize, seed: &mut i64)
        -> Vec<u8> {
    let mut s: Vec<u8> = Vec::new();
    for _t in 0..len {
        let k = next_random(seed) % 26;
        s.push(b'a' + k as u8);
    }
    s
}

fn main() {
    let mut seed: i64 = 3734;
    let mut check: i64 = 0;
    for _case in 0..2000 {
        let half = gen_string(150, &mut seed);
        let mut s: Vec<u8> = Vec::new();
        for ch in half.iter() {
            s.push(*ch);
        }
        for back in 0..half.len() {
            s.push(half[half.len() - 1 - back]);
        }
        let target = gen_string(300, &mut seed);
        let ans = smallest_palindromic_permutation_greater(&s, &target);
        check = (check * 131
            + ans.len() as i64) % 1000000007;
        for ch in ans.iter() {
            check = (check * 131 + *ch as i64)
                % 1000000007;
        }
    }
    println!("2000 cases: checksum {}", check);
}
