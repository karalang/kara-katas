// Bench for LeetCode #3720: the star
// arm on 2000 cases generated in the
// loop, each an s and then a target of
// 300 letters over 'a'..'z' from the LCG
// seeded 3720 (state = (state *
// 1103515245 + 12345) % 2147483648, draw
// = state / 65536), continuing across
// cases. Each case walks the equal
// prefix keeping letter counts and the
// last feasible pivot, then emits the
// pivot answer; generation is inside the
// timed region for every implementation.
// The sink folds each answer string with
// fold_str (fold(check, len), then
// fold(acc, code) per character, fold(c,
// v) = (c * 131 + v) % 1000000007) and
// prints "2000 cases: checksum N".
//
fn smallest_permutation_greater(
        s: &[u8], target: &[u8]) -> Vec<u8> {
    let mut counts = [0i64; 26];
    for ch in s.iter() {
        counts[(*ch - b'a') as usize] += 1;
    }
    let mut best_pos: i64 = -1;
    let mut best_char: usize = 0;
    for i in 0..target.len() {
        let t = (target[i] - b'a') as usize;
        let mut c = t + 1;
        while c < 26 && counts[c] == 0 {
            c += 1;
        }
        if c < 26 {
            best_pos = i as i64;
            best_char = c;
        }
        if counts[t] == 0 {
            break;
        }
        counts[t] -= 1;
    }
    if best_pos < 0 {
        return Vec::new();
    }
    let pivot = best_pos as usize;
    let mut rest = [0i64; 26];
    for ch in s.iter() {
        rest[(*ch - b'a') as usize] += 1;
    }
    for i in 0..pivot {
        rest[(target[i] - b'a') as usize] -= 1;
    }
    rest[best_char] -= 1;
    let mut out: Vec<u8> = Vec::new();
    for i in 0..pivot {
        out.push(target[i]);
    }
    out.push(b'a' + best_char as u8);
    for c in 0..26 {
        for _t in 0..rest[c] {
            out.push(b'a' + c as u8);
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn gen_string(seed: &mut i64) -> Vec<u8> {
    let mut s: Vec<u8> = Vec::new();
    for _t in 0..300 {
        let k = next_random(seed) % 26;
        s.push(b'a' + k as u8);
    }
    s
}

fn main() {
    let mut seed: i64 = 3720;
    let mut check: i64 = 0;
    for _case in 0..2000 {
        let s = gen_string(&mut seed);
        let target = gen_string(&mut seed);
        let ans =
            smallest_permutation_greater(
                &s, &target);
        check = (check * 131
            + ans.len() as i64) % 1000000007;
        for ch in ans.iter() {
            check = (check * 131 + *ch as i64)
                % 1000000007;
        }
    }
    println!("2000 cases: checksum {}", check);
}
