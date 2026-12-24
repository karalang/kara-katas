// LeetCode #3490 bench -- Rust: the star arm
// (memoized recursive digit DP over the bound
// digits, state (pos, tight, started, has_zero,
// sum, capped prod), pow10 shortcut for started
// has_zero non-tight states, answer F(r) -
// F(l - 1)) on 50 random ranges from the LCG
// (seed 3490): each range draws l in [1, 10^9)
// and a width in [0, 10^8) from two LCG draws
// apiece (one draw tops out at 32767), r capped
// at 999999999. Generation is inside the timed
// region. The checksum folds in each answer as
// (check * 131 + got) % 1000000007.

use std::collections::HashMap;

fn cap_product(prod: i64) -> i64 {
    let mut p = prod;
    if p == 0 {
        return 0;
    }
    while p % 128 == 0 {
        p /= 2;
    }
    while p % 243 == 0 {
        p /= 3;
    }
    while p % 125 == 0 {
        p /= 5;
    }
    while p % 343 == 0 {
        p /= 7;
    }
    p
}

fn pow10(n: i64) -> i64 {
    let mut result = 1;
    for _ in 0..n {
        result *= 10;
    }
    result
}

fn count_upto_rec(
    digits: &[i64],
    pos: i64,
    tight: bool,
    started: bool,
    has_zero: bool,
    sum: i64,
    prod: i64,
    memo: &mut HashMap<(i64, bool, bool, i64, i64), i64>,
) -> i64 {
    if pos == digits.len() as i64 {
        if started && (has_zero || prod % sum == 0) {
            return 1;
        }
        return 0;
    }
    if started && has_zero && !tight {
        return pow10(digits.len() as i64 - pos);
    }
    let key = (pos, started, has_zero, sum, prod);
    if !tight {
        if let Some(&cached) = memo.get(&key) {
            return cached;
        }
    }
    let limit = if tight { digits[pos as usize] } else { 9 };
    let mut total = 0;
    for d in 0..limit + 1 {
        let next_tight = tight && d == limit;
        if !started && d == 0 {
            total += count_upto_rec(
                digits, pos + 1, next_tight, false, false, 0, 1, memo,
            );
        } else if !started {
            total += count_upto_rec(
                digits, pos + 1, next_tight, true, false, d, d, memo,
            );
        } else if d == 0 {
            total += count_upto_rec(
                digits, pos + 1, next_tight, true, true, sum, 0, memo,
            );
        } else {
            total += count_upto_rec(
                digits,
                pos + 1,
                next_tight,
                true,
                has_zero,
                sum + d,
                cap_product(prod * d),
                memo,
            );
        }
    }
    if !tight {
        memo.insert(key, total);
    }
    total
}

fn count_upto(x: i64) -> i64 {
    if x <= 0 {
        return 0;
    }
    let mut digits: Vec<i64> = Vec::new();
    let mut rest = x;
    while rest > 0 {
        digits.push(rest % 10);
        rest /= 10;
    }
    digits.reverse();
    let mut memo: HashMap<(i64, bool, bool, i64, i64), i64> =
        HashMap::new();
    count_upto_rec(&digits, 0, true, false, false, 0, 1, &mut memo)
}

fn beautiful_numbers(l: i64, r: i64) -> i64 {
    count_upto(r) - count_upto(l - 1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3490;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let d1 = next_random(&mut seed);
        let d2 = next_random(&mut seed);
        let l = 1 + (d1 * 32768 + d2) % 999999999;
        let d3 = next_random(&mut seed);
        let d4 = next_random(&mut seed);
        let width = (d3 * 32768 + d4) % 100000000;
        let mut r = l + width;
        if r > 999999999 {
            r = 999999999;
        }
        check = (check * 131 + beautiful_numbers(l, r)) % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
