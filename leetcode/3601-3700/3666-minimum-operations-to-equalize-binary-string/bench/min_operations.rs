// Bench for LeetCode #3666: the star
// arm on 200 cases generated in the
// loop. Each case is a binary string
// of n = 20000 characters drawn from
// the LCG seeded 3666 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536 --
// continuing across cases. The first
// draw of a case sets k = 1 + draw %
// 10; each character is then '0' on
// an even draw and '1' on an odd one,
// so about half the string is zeros
// and the small k makes the answer
// large when it exists at all: 146 of
// the 200 cases answer between 1 and
// 10154 operations and 54 are
// impossible, scanning the whole
// i loop to n. Every case counts all
// 20000 characters before the
// parity-and-capacity loop, so no
// case exits early. The work is the
// zero count and the i loop, on top
// of the same generation loop every
// implementation runs. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + answer + 2) % 1000000007 and
// prints "200 cases: checksum N".

fn min_operations(s: &str, k: i64) -> i64 {
    let n = s.chars().count() as i64;
    let z = s.matches('0').count() as i64;
    if z == 0 {
        return 0;
    }
    if k <= 0 || k > n {
        return -1;
    }
    for i in 1..n + 1 {
        if (i * k - z) % 2 != 0 {
            continue;
        }
        let cap_zero = if i % 2 == 1 { i } else { i - 1 };
        let cap_one = if i % 2 == 0 { i } else { i - 1 };
        let mut lo = z.max(i * k - (n - z) * cap_one);
        let hi = (z * cap_zero).min(i * k);
        if (lo - z) % 2 != 0 {
            lo += 1;
        }
        if lo <= hi {
            return i;
        }
    }
    -1
}

fn main() {
    let mut state: i64 = 3666;
    let mut check: i64 = 0;
    for _case in 0..200 {
        state = (state * 1103515245 + 12345) % 2147483648;
        let k = 1 + (state / 65536) % 10;
        let mut s = String::with_capacity(20000);
        for _j in 0..20000 {
            state = (state * 1103515245 + 12345) % 2147483648;
            s.push(if (state / 65536) % 2 == 0 {
                '0'
            } else {
                '1'
            });
        }
        let ans = min_operations(&s, k);
        check = (check * 131 + ans + 2) % 1000000007;
    }
    println!("200 cases: checksum {}", check);
}
