// Bench for LeetCode #3628: the star
// arm on 20 queries, each a
// 100000-character uppercase string
// (the constraint ceiling) generated in
// the loop from the LCG seeded 3628 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across queries. Each
// character is 'A' + draw % 26, one
// draw per character, so about a
// twenty-sixth of the string is each of
// 'L', 'C' and 'T' and the answers run
// near 10^10, past the checksum
// modulus. Generation is inside the
// timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got
// % 1000000007) % 1000000007, reducing
// got first, and prints "20 cases:
// checksum N".
//

fn lct_subsequences(s: &str) -> i64 {
    let mut r: i64 = 0;
    for c in s.chars() {
        if c == 'T' {
            r += 1;
        }
    }
    let mut l: i64 = 0;
    let mut lc: i64 = 0;
    let mut ct: i64 = 0;
    let mut lct: i64 = 0;
    let mut best_c: i64 = 0;
    for c in s.chars() {
        if l * r > best_c {
            best_c = l * r;
        }
        if c == 'L' {
            l += 1;
        } else if c == 'C' {
            lc += l;
            ct += r;
        } else if c == 'T' {
            lct += lc;
            r -= 1;
        }
    }
    if l * r > best_c {
        best_c = l * r;
    }
    let mut gain = ct;
    if lc > gain {
        gain = lc;
    }
    if best_c > gain {
        gain = best_c;
    }
    lct + gain
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3628;
    let mut check: i64 = 0;
    for _q in 0..20 {
        let mut s = String::with_capacity(100000);
        for _i in 0..100000 {
            let r = next_random(&mut state);
            s.push((b'A' + (r % 26) as u8) as char);
        }
        check = (check * 131
            + lct_subsequences(&s) % 1000000007)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
