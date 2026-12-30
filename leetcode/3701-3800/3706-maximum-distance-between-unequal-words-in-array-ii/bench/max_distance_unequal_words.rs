// Bench for LeetCode #3706: the star arm on
// 2000 cases generated in the loop. The LCG
// seeded 3706 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases. Each case is 2000
// copies of one 32-character pool word with a
// single differing pool word near the middle:
// pos = 900 + draw % 201, then the differing
// word is pool[1 + draw % 3]; the pool words
// differ only in their last character, so
// every comparison scans the full word. This
// is the hard shape for the star arm -- the
// ends agree and the only differing word is
// interior, so both inward scans run about
// half the array instead of stopping at an
// end -- and the answer is max(pos + 1,
// 2000 - pos). Generation is inside the timed
// region for every implementation: each case
// builds its Vec<String> by pushing a copy
// of the pool word 2000 times, then assigns
// the differing word. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007 -- ans is at most 2000, so the
// fold is exact in i64 -- and prints "2000
// cases: checksum N".
//

fn max_distance_unequal_words(
        words: &[String]) -> i64 {
    let n = words.len() as i64;
    if n < 2 {
        return 0;
    }
    if words[0] != words[(n - 1) as usize] {
        return n;
    }
    let mut j = n - 1;
    while j > 0
            && words[j as usize] == words[0] {
        j -= 1;
    }
    if j == 0 {
        return 0;
    }
    let mut i: i64 = 0;
    while words[i as usize]
            == words[(n - 1) as usize] {
        i += 1;
    }
    (j + 1).max(n - i)
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let pool: [&str; 4] = [
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab",
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaac",
        "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaad",
    ];
    let mut state: i64 = 3706;
    let mut check: i64 = 0;
    for _case in 0..2000 {
        let pos = 900 + next_random(&mut state)
            % 201;
        let diff = 1 + next_random(&mut state)
            % 3;
        let mut words: Vec<String> = Vec::new();
        for _i in 0..2000 {
            words.push(pool[0].to_string());
        }
        words[pos as usize] =
            pool[diff as usize].to_string();
        check = fold(check,
            max_distance_unequal_words(&words));
    }
    println!("2000 cases: checksum {}", check);
}
