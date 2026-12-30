// Bench for LeetCode #3662: the star
// arm on 120 cases generated in the
// loop. Each case is a string of n =
// 25000 lowercase letters drawn from
// the LCG seeded 3662 -- state = (state
// * 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across cases. The first draw of a
// case sets k to 950 or 1000 by its
// parity; each letter is then 'a' +
// draw % 26, so each of the 26 letters
// occurs about 962 times and roughly
// half of them fall below either
// threshold: kept results run from 4645
// to all 25000 characters, about 15676
// on average, and every case counts all
// 25000 letters and builds its result,
// so no case exits early. The work is
// the two passes over the string --
// counting into the 26-slot table, then
// filtering into the output -- on top
// of the same generation loop every
// implementation runs. Generation is
// inside the timed region for every
// implementation. The sink folds each
// result as fold(check, result length)
// then fold(check, char code) per
// character, where fold(check, v) =
// (check * 131 + v) % 1000000007, and
// prints "120 cases: checksum N".

fn filter_characters(s: &str, k: i64)
        -> String {
    if k <= 1 {
        return String::new();
    }
    let mut counts = [0i64; 26];
    let mut other: Vec<(char, i64)> =
        Vec::new();
    for c in s.chars() {
        let idx = c as i64 - 'a' as i64;
        if (0..26).contains(&idx) {
            counts[idx as usize] += 1;
        } else if let Some(pair) = other
            .iter_mut().find(|p| p.0 == c) {
            pair.1 += 1;
        } else {
            other.push((c, 1));
        }
    }
    let mut out = String::new();
    for c in s.chars() {
        let idx = c as i64 - 'a' as i64;
        let copies =
            if (0..26).contains(&idx) {
                counts[idx as usize]
            } else {
                other.iter()
                    .find(|p| p.0 == c)
                    .map(|p| p.1).unwrap_or(0)
            };
        if copies < k {
            out.push(c);
        }
    }
    out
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
    let mut state: i64 = 3662;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let k = if next_random(&mut state) % 2
                == 0 {
            950
        } else {
            1000
        };
        let mut s = String::new();
        for _i in 0..25000 {
            let c = (b'a'
                + (next_random(&mut state)
                    % 26) as u8) as char;
            s.push(c);
        }
        let ans = filter_characters(&s, k);
        check = fold(check,
            ans.chars().count() as i64);
        for c in ans.chars() {
            check = fold(check, c as i64);
        }
    }
    println!("120 cases: checksum {}", check);
}
