// Bench for LeetCode #3582: the star
// arm on 100000 captions of length 150
// (the constraint ceiling), generated
// in the loop from the LCG (seed 3582,
// continuing across cases): each
// character from one draw t -- a space
// when t % 8 == 0, otherwise the letter
// (t / 8) % 26, uppercase exactly when
// (t / 208) % 2 == 1 -- so most tags
// hit the 100-character truncation.
// Generation is inside the timed region
// for every implementation. The sink
// folds every tag as in the harness:
// its length, then each character's
// code, every step check = (check * 131
// + got % 1000000007 + 1) % 1000000007,
// and prints "100000 cases: checksum
// N".

fn generate_tag(caption: &str) -> String {
    let mut out = String::new();
    out.push('#');
    let mut in_word = false;
    let mut seen_word = false;
    for c in caption.chars() {
        if out.len() >= 100 {
            break;
        }
        if c.is_ascii_alphabetic() {
            if in_word {
                out.push(c.to_ascii_lowercase());
            } else if seen_word {
                out.push(c.to_ascii_uppercase());
                in_word = true;
            } else {
                out.push(c.to_ascii_lowercase());
                seen_word = true;
                in_word = true;
            }
        } else {
            in_word = false;
        }
    }
    out
}

fn fold_check(check: i64, got: i64) -> i64 {
    (check * 131 + got % 1000000007 + 1)
        % 1000000007
}

fn fold_str(check: i64, got: &str) -> i64 {
    let mut check =
        fold_check(check, got.len() as i64);
    for c in got.chars() {
        check = fold_check(check, c as i64);
    }
    check
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3582;
    let mut check: i64 = 0;
    for _case in 0..100000 {
        let mut caption = String::new();
        for _i in 0..150 {
            let t = next_random(&mut seed);
            if t % 8 == 0 {
                caption.push(' ');
            } else if (t / 208) % 2 == 0 {
                caption.push(
                    (97 + (t / 8) % 26) as u8
                        as char);
            } else {
                caption.push(
                    (65 + (t / 8) % 26) as u8
                        as char);
            }
        }
        check = fold_str(check,
            &generate_tag(&caption));
    }
    println!("100000 cases: checksum {}", check);
}
