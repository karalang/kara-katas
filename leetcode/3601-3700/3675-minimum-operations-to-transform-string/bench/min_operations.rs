// Bench for LeetCode #3675: the star arm on 120
// cases generated in the loop. Each case is a
// string of n = 25000 lowercase letters drawn from
// the LCG seeded 3675 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw = state /
// 65536 -- continuing across cases. The first draw
// of a case sets a base letter, draw % 23, and each
// letter is then base + draw % 4, so a case uses a
// four-letter window of the alphabet and its
// answer, set by the smallest non-'a' letter
// present, varies from case to case (4 to 25 over
// these 120 cases) instead of saturating at 25 as a
// full-alphabet string of this length would. Every
// case scans all 25000 letters taking the maximum
// distance to 'a', so no case exits early.
// Generation is inside the timed region for every
// implementation. The sink folds each answer as
// check = (check * 131 + ans) % 1000000007 and
// prints "120 cases: checksum N".

fn min_operations(s: &str) -> i64 {
    s.chars()
        .filter(|c| ('a'..='z').contains(c))
        .map(|c| (26 - (c as i64
            - 'a' as i64)) % 26)
        .max()
        .unwrap_or(0)
}

fn fold(check: i64, ans: i64) -> i64 {
    (check * 131 + ans) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3675;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let base = next_random(&mut state)
            % 23;
        let mut s = String::new();
        for _i in 0..25000 {
            let c = (b'a' + (base
                + next_random(&mut state) % 4)
                as u8) as char;
            s.push(c);
        }
        check = fold(check, min_operations(&s));
    }
    println!("120 cases: checksum {}", check);
}
