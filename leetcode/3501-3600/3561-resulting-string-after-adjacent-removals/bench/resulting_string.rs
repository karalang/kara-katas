// LeetCode #3561 bench -- Rust: the star
// arm (one left-to-right stack pass,
// popping on a consecutive pair) on
// 100000 strings generated in the loop
// from the LCG (seed 3561): length
// 48..80, an alphabet size in {3, 5, 26}
// and a base letter, letters drawn as
// base plus an offset modulo the
// alphabet size (mod 26), so
// cancellations and cascades are
// frequent and the circular pair occurs.
// Generation is inside the timed region
// for every implementation. The checksum
// folds in every result as its length,
// then each letter's value 1..26, every
// step folding as check = (check * 131 +
// got % 1000000007 + 1) % 1000000007.

fn resulting_string(s: &str) -> String {
    let mut stack: Vec<char> = Vec::new();
    for c in s.chars() {
        let cancel = match stack.last() {
            Some(top) => {
                let d = (*top as i64 - c as i64).abs();
                d == 1 || d == 25
            }
            None => false,
        };
        if cancel {
            stack.pop();
        } else {
            stack.push(c);
        }
    }
    stack.into_iter().collect()
}

fn fold_check(check: i64, got: i64) -> i64 {
    (check * 131 + got % 1000000007 + 1)
        % 1000000007
}

fn fold_str(check: i64, got: &str) -> i64 {
    let mut check =
        fold_check(check, got.len() as i64);
    for c in got.chars() {
        check = fold_check(check, c as i64 - 96);
    }
    check
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3561;
    let mut check: i64 = 0;
    for _case in 0..100000 {
        let n = 48 + next_random(&mut seed) % 33;
        let alpha = [3, 5, 26]
            [(next_random(&mut seed) % 3) as usize];
        let base = next_random(&mut seed) % 26;
        let mut s = String::new();
        for _i in 0..n {
            let v = (base
                + next_random(&mut seed) % alpha)
                % 26;
            s.push((97 + v) as u8 as char);
        }
        check = fold_str(check,
            &resulting_string(&s));
    }
    println!("100000 cases: checksum {}", check);
}
