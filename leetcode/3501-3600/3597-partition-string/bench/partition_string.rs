// Bench for LeetCode #3597: the star
// arm on 20 cases of 100000 lowercase
// letters each (the constraint ceiling
// length), generated in the loop.
// Letters are uniform in "a".."z" from
// the LCG seeded 3597 -- state = (state
// * 1103515245 + 12345) % 2147483648,
// draw = state / 65536, letter = "a" +
// draw % 26 -- with the state carried
// across cases, so each case is a fresh
// ceiling-length string and the seen
// set starts empty for every case.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check
// * 131 + got) % 1000000007, folding
// first the segment count, then for
// each segment its length and its
// letter codes ("a" is 1, up to "z" is
// 26), and prints "20 cases: checksum
// N".

use std::collections::HashSet;

fn partition_string(s: &str) -> Vec<String> {
    let mut seen: HashSet<String> =
        HashSet::new();
    let mut ans: Vec<String> = Vec::new();
    let mut cur = String::new();
    for c in s.chars() {
        cur.push(c);
        if !seen.contains(&cur) {
            seen.insert(cur.clone());
            ans.push(cur.clone());
            cur.clear();
        }
    }
    ans
}

fn fold(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn fold_ans(check: i64, ans: &[String]) -> i64 {
    let mut c = fold(check, ans.len() as i64);
    for seg in ans {
        c = fold(c, seg.len() as i64);
        for ch in seg.chars() {
            c = fold(c, ch as i64 - 96);
        }
    }
    c
}

fn main() {
    let mut state: i64 = 3597;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut s = String::new();
        for _i in 0..100000 {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            let k = (state / 65536) % 26;
            s.push((97 + k) as u8 as char);
        }
        check = fold_ans(check,
            &partition_string(&s));
    }
    println!("20 cases: checksum {}", check);
}
