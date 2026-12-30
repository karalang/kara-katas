// Bench for LeetCode #3707: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3707 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// 100-character string (the length ceiling)
// drawn one character at a time over the full
// alphabet (draw % 26); generation is inside
// the timed region for every implementation.
// Each case sums the total, rejects an odd
// total, and walks the prefix toward half the
// total. The sink folds each answer as a bit
// with fold(check, bit), where fold(check, v)
// = (check * 131 + v) % 1000000007, and prints
// "20000 cases: checksum N" (741 of the cases
// answer true).
//

fn equal_score_substrings(s: &str) -> bool {
    let cs: Vec<char> = s.chars().collect();
    if cs.len() < 2 {
        return false;
    }
    let mut total: i64 = 0;
    for c in cs.iter() {
        total += *c as i64 - 96;
    }
    if total % 2 == 1 {
        return false;
    }
    let target = total / 2;
    let mut prefix: i64 = 0;
    for i in 0..cs.len() - 1 {
        prefix += cs[i] as i64 - 96;
        if prefix == target {
            return true;
        }
        if prefix > target {
            return false;
        }
    }
    false
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn bit(ans: bool) -> i64 {
    if ans {
        1
    } else {
        0
    }
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let alpha: Vec<char> =
        "abcdefghijklmnopqrstuvwxyz"
            .chars()
            .collect();
    let mut state: i64 = 3707;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let mut s = String::new();
        for _t in 0..100 {
            let k = next_random(&mut state)
                % 26;
            s.push(alpha[k as usize]);
        }
        check = fold(
            check,
            bit(equal_score_substrings(&s)),
        );
    }
    println!("20000 cases: checksum {}", check);
}
