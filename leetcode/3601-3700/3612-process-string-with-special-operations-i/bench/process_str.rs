// Bench for LeetCode #3612: the
// star arm on 1000 strings
// generated in the loop from the
// LCG seeded 3612 -- state = (state
// * 1103515245 + 12345) %
// 2147483648, draw = state / 65536
// -- continuing across cases. Each
// string is 4 + draw % 3 lowercase
// letters (each letter a draw
// modulo 26), then fourteen '#'
// operations with a '%' interleaved
// after the fifth and tenth '#',
// for a length of 20..22. The
// fourteen doublings grow the 4..6
// starting letters to a result of
// 65536..98304 characters, and the
// two reversals exercise the star
// arm's lazy flag at large sizes:
// '#' materializes the logical
// order and duplicates it, '%'
// itself is O(1). Generation is
// inside the timed region for every
// implementation. The sink folds
// each result's length and the
// character codes at positions 0,
// len/4, len/2, 3*len/4 and len-1,
// each as check = (check * 131 +
// value) % 1000000007, and prints
// "1000 cases: checksum N".

use std::collections::VecDeque;

fn process_str(s: &str) -> String {
    let mut d: VecDeque<char> =
        VecDeque::new();
    let mut rev = false;
    for c in s.chars() {
        if c == '*' {
            if !d.is_empty() {
                if rev {
                    d.pop_front();
                } else {
                    d.pop_back();
                }
            }
        } else if c == '#' {
            if rev {
                d = d.iter().rev().copied()
                    .collect();
                rev = false;
            }
            let copy = d.clone();
            d.extend(copy);
        } else if c == '%' {
            rev = !rev;
        } else if rev {
            d.push_front(c);
        } else {
            d.push_back(c);
        }
    }
    if rev {
        d.iter().rev().collect()
    } else {
        d.iter().collect()
    }
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn main() {
    let alphabet: Vec<char> =
        ('a'..='z').collect();
    let mut state: i64 = 3612;
    let mut check: i64 = 0;
    for _case in 0..1000 {
        let letters = 4
            + next_random(&mut state) % 3;
        let mut cs: Vec<char> = Vec::new();
        for _i in 0..letters {
            cs.push(alphabet[
                (next_random(&mut state)
                    % 26) as usize]);
        }
        for k in 1..15 {
            cs.push('#');
            if k == 5 || k == 10 {
                cs.push('%');
            }
        }
        let s: String = cs.iter().collect();
        let ans = process_str(&s);
        let n = ans.len() as i64;
        check = fold(check, n);
        let positions = [0, n / 4, n / 2,
            3 * n / 4, n - 1];
        for pos in positions {
            check = fold(check,
                ans.as_bytes()[pos as usize]
                    as i64);
        }
    }
    println!("1000 cases: checksum {}",
        check);
}
