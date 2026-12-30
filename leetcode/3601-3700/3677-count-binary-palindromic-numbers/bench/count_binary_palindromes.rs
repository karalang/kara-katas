// Bench for LeetCode #3677: the star arm on
// 200000 cases generated in the loop. Each
// case takes two steps of the LCG seeded 3677,
// state = (state * 1103515245 + 12345) %
// 2147483648, giving a and b, and combines
// them as n = (a % 1000000) * 1000000000 +
// (b % 1000000000), so n ranges over
// 0..10^15, touching the constraint ceiling's
// scale. Each case runs the full star arm, the
// prefix-mirror closed form. Generation is
// inside the timed region for every
// implementation. The sink folds every answer
// as check = (check * 131 + ans) % 1000000007
// and prints "200000 cases: checksum N".
//

fn count_binary_palindromes(n: i64) -> i64 {
    if n == 0 {
        return 1;
    }
    let len = 64 - n.leading_zeros() as i64;
    let half = (len + 1) / 2;
    let shift = len - half;
    let prefix = n >> shift;
    let m = len - 1;
    let shorter = if m == 0 {
        0
    } else if m % 2 == 0 {
        (1 << (m / 2 + 1)) - 2
    } else {
        3 * (1 << (m / 2)) - 2
    };
    let x = if len % 2 == 0 {
        prefix
    } else {
        prefix / 2
    };
    let mut rev: i64 = 0;
    for i in 0..shift {
        rev = rev * 2 + ((x >> i) & 1);
    }
    let pal = (prefix << shift) | rev;
    let mut ans = 1 + shorter
        + (prefix - (1 << (half - 1)));
    if pal <= n {
        ans += 1;
    }
    ans
}

fn main() {
    let mut state: i64 = 3677;
    let mut check: i64 = 0;
    for _case in 0..200000 {
        state = (state * 1103515245
            + 12345) % 2147483648;
        let a = state;
        state = (state * 1103515245
            + 12345) % 2147483648;
        let b = state;
        let n = (a % 1000000) * 1000000000
            + (b % 1000000000);
        let ans = count_binary_palindromes(n);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("200000 cases: checksum {}", check);
}
