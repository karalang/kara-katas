// LeetCode #3519 bench -- Rust: the
// star arm (repeated string division to
// base b, then a tight / previous-digit /
// started digit DP, F(r) - F(l - 1)) on
// 400 queries. Each query draws two
// 100-digit decimal bounds from the LCG
// (seed 3519; first digit 1..9, then 99
// digits 0..9), orders them, then draws a
// base in 2..=10. Generation is inside
// the timed region for every
// implementation. The checksum folds each
// answer as check = (check * 131 + ans)
// % 1000000007.

fn decimal_digits(s: &[u8]) -> Vec<i64> {
    s.iter().map(|&ch| (ch - b'0') as i64)
        .collect()
}

fn is_zero_digits(digits: &[i64]) -> bool {
    digits.len() == 1 && digits[0] == 0
}

fn divmod_small(digits: &[i64],
        b: i64) -> (Vec<i64>, i64) {
    let mut quotient: Vec<i64> = Vec::new();
    let mut rem: i64 = 0;
    for &d in digits {
        let cur = rem * 10 + d;
        let q = cur / b;
        rem = cur % b;
        if !quotient.is_empty() || q > 0 {
            quotient.push(q);
        }
    }
    if quotient.is_empty() {
        quotient.push(0);
    }
    (quotient, rem)
}

fn to_base_digits(s: &[u8], b: i64) -> Vec<i64> {
    let mut digits = decimal_digits(s);
    if is_zero_digits(&digits) {
        return digits;
    }
    let mut reversed: Vec<i64> = Vec::new();
    while !is_zero_digits(&digits) {
        let (quotient, rem) =
            divmod_small(&digits, b);
        reversed.push(rem);
        digits = quotient;
    }
    reversed.iter().rev().cloned().collect()
}

fn decrement_decimal(s: &[u8]) -> Vec<u8> {
    let mut digits = decimal_digits(s);
    let mut i = digits.len() - 1;
    while digits[i] == 0 {
        digits[i] = 9;
        i -= 1;
    }
    digits[i] -= 1;
    let mut start = 0;
    while start + 1 < digits.len()
            && digits[start] == 0 {
        start += 1;
    }
    digits[start..].iter()
        .map(|&d| b'0' + d as u8).collect()
}

fn bad_input(l: &[u8], r: &[u8], b: i64) -> bool {
    if !(2..=10).contains(&b) {
        return true;
    }
    if l.is_empty() || r.is_empty() {
        return true;
    }
    if l.len() != r.len() {
        return l.len() > r.len();
    }
    l > r
}

fn count_leq_digits(digits: &[i64],
        b: i64) -> i64 {
    let mut loose = vec![0i64; b as usize];
    let mut not_started: i64 = 0;
    let mut tight_prev: i64 = 0;
    let mut tight_started = false;
    let mut tight_alive = true;
    for &lim in digits {
        let mut next_loose =
            vec![0i64; b as usize];
        let mut next_not_started = not_started;
        let mut prefix: i64 = 0;
        for d in 0..b {
            prefix = (prefix
                + loose[d as usize]) % 1000000007;
            let mut ways = prefix;
            if d >= 1 {
                ways += not_started;
            }
            next_loose[d as usize] =
                ways % 1000000007;
        }
        if tight_alive {
            for d in 0..lim {
                if !tight_started {
                    if d == 0 {
                        next_not_started += 1;
                    } else {
                        next_loose[d as usize] += 1;
                    }
                } else if d >= tight_prev {
                    next_loose[d as usize] += 1;
                }
            }
        }
        loose = next_loose;
        not_started = next_not_started % 1000000007;
        if tight_alive {
            if !tight_started && lim == 0 {
            } else if !tight_started {
                tight_started = true;
                tight_prev = lim;
            } else if lim >= tight_prev {
                tight_prev = lim;
            } else {
                tight_alive = false;
            }
        }
    }
    let mut total = not_started;
    for d in 0..b {
        total = (total + loose[d as usize])
            % 1000000007;
    }
    if tight_alive {
        total = (total + 1) % 1000000007;
    }
    total
}

fn count_leq_string(s: &[u8], b: i64) -> i64 {
    count_leq_digits(&to_base_digits(s, b), b)
}

fn count_numbers(l: &[u8], r: &[u8],
        b: i64) -> i64 {
    if bad_input(l, r, b) {
        return 0;
    }
    let mut ans = count_leq_string(r, b);
    if l != b"0" {
        ans -= count_leq_string(
            &decrement_decimal(l), b);
    }
    (ans + 1000000007) % 1000000007
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn gen_bound(seed: &mut i64) -> Vec<u8> {
    let mut out: Vec<u8> = Vec::new();
    out.push(b'0' + (1 + next_random(seed) % 9) as u8);
    for _i in 0..99 {
        out.push(b'0' + (next_random(seed) % 10) as u8);
    }
    out
}

fn main() {
    let mut seed: i64 = 3519;
    let mut check: i64 = 0;
    for _q in 0..400 {
        let l = gen_bound(&mut seed);
        let r = gen_bound(&mut seed);
        let b = 2 + next_random(&mut seed) % 9;
        let ans = if r < l {
            count_numbers(&r, &l, b)
        } else {
            count_numbers(&l, &r, b)
        };
        check = (check * 131 + ans) % 1000000007;
    }
    println!("400 queries: checksum {}", check);
}
