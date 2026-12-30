// Bench for LeetCode #3694: the star arm on
// 200 cases generated in the loop. The LCG
// seeded 3694 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// string of 10000 moves, each letter
// "UDLR"[draw % 4] after one LCG step, followed
// by one more draw giving k uniform in
// 1..10000, so about 5000 windows slide per
// case and the distinct final points run from
// 19 to 2467, about 1279 on average. Each case
// sums the total displacement and the first
// window, then slides the window, inserting
// total minus window into a set of points;
// generation is inside the timed region for
// every implementation. The sink folds each
// result as fold(check, result), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "200 cases:
// checksum N".
//

use std::collections::HashSet;

fn delta(c: char) -> (i64, i64) {
    match c {
        'U' => (0, 1),
        'D' => (0, -1),
        'L' => (-1, 0),
        'R' => (1, 0),
        _ => (0, 0),
    }
}

fn distinct_points(s: &str, k: i64) -> i64 {
    let cs: Vec<char> = s.chars().collect();
    let n = cs.len() as i64;
    if k < 1 || k > n {
        return 0;
    }
    let (mut total_x, mut total_y) = (0i64, 0i64);
    for &c in cs.iter() {
        let d = delta(c);
        total_x += d.0;
        total_y += d.1;
    }
    let (mut win_x, mut win_y) = (0i64, 0i64);
    for i in 0..k as usize {
        let d = delta(cs[i]);
        win_x += d.0;
        win_y += d.1;
    }
    let mut seen: HashSet<(i64, i64)> =
        HashSet::new();
    seen.insert((total_x - win_x,
        total_y - win_y));
    for start in 1..(n - k + 1) as usize {
        let out = delta(cs[start - 1]);
        let inn = delta(cs[start + k as usize - 1]);
        win_x += inn.0 - out.0;
        win_y += inn.1 - out.1;
        seen.insert((total_x - win_x,
            total_y - win_y));
    }
    seen.len() as i64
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
    let alphabet = ['U', 'D', 'L', 'R'];
    let mut state: i64 = 3694;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut s = String::new();
        for _i in 0..10000 {
            s.push(alphabet[
                (next_random(&mut state) % 4)
                    as usize]);
        }
        let k = 1 + next_random(&mut state) % 10000;
        check = fold(check,
            distinct_points(&s, k));
    }
    println!("200 cases: checksum {}", check);
}
