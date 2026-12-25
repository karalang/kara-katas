// Bench for LeetCode #3606: the star
// arm on 16 cases generated in the
// loop. Each case has n = 20000
// coupons drawn from the LCG seeded
// 3606 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state
// / 65536 -- continuing across cases.
// Per coupon: code length 4 + draw %
// 9, then that many characters from
// the 64-char alphabet A-Za-z0-9_@
// (so about one code in eight
// contains '@' and is invalid),
// business line options[draw % 6]
// over the four valid lines plus
// "invalid" and "Electronics", and
// active exactly when draw % 4 != 0.
// Generation is inside the timed
// region for every implementation.
// The sink folds each result as in
// the harness -- result length, then
// per code its length and char codes,
// fold(check, v) = (check * 131 + v)
// % 1000000007 -- and prints "16
// cases: checksum N".

fn star_rank(line: &str) -> i64 {
    match line {
        "electronics" => 0,
        "grocery" => 1,
        "pharmacy" => 2,
        "restaurant" => 3,
        _ => -1,
    }
}

fn star_valid_code(code: &str) -> bool {
    !code.is_empty()
        && code.chars().all(|c|
            c.is_ascii_alphanumeric()
                || c == '_')
}

fn validate_coupons(code: &[String],
        business_line: &[String],
        is_active: &[bool]) -> Vec<String> {
    let n = code.len()
        .min(business_line.len())
        .min(is_active.len());
    let mut pairs: Vec<(i64, String)> =
        Vec::new();
    for i in 0..n {
        let rank = star_rank(&business_line[i]);
        if is_active[i] && rank >= 0
                && star_valid_code(&code[i]) {
            pairs.push((rank, code[i].clone()));
        }
    }
    pairs.sort_by_key(|p| (p.0, p.1.clone()));
    pairs.iter().map(|p| p.1.clone()).collect()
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
    let alphabet: Vec<char> =
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_@".chars().collect();
    let options = ["electronics", "grocery",
        "pharmacy", "restaurant",
        "invalid", "Electronics"];
    let n: i64 = 20000;
    let mut state: i64 = 3606;
    let mut check: i64 = 0;
    for _case in 0..16 {
        let mut code: Vec<String> = Vec::new();
        let mut line: Vec<String> = Vec::new();
        let mut active: Vec<bool> = Vec::new();
        for _i in 0..n {
            let len = 4 + next_random(&mut state) % 9;
            let mut s = String::new();
            for _j in 0..len {
                s.push(alphabet[
                    (next_random(&mut state) % 64)
                        as usize]);
            }
            code.push(s);
            line.push(options[
                (next_random(&mut state) % 6)
                    as usize].to_string());
            active.push(
                next_random(&mut state) % 4 != 0);
        }
        let ans = validate_coupons(&code,
            &line, &active);
        check = fold(check, ans.len() as i64);
        for c in &ans {
            check = fold(check, c.len() as i64);
            for ch in c.chars() {
                check = fold(check, ch as i64);
            }
        }
    }
    println!("16 cases: checksum {}", check);
}
