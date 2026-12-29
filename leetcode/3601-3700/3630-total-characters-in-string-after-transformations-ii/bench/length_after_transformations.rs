// Bench for LeetCode #3630: the star
// arm on 6 queries, each a
// 100000-character lowercase string
// (the constraint ceiling) with a
// nums array whose entries are
// uniform in 1..25 and a t just
// below 10^9 (the constraint
// ceiling), all generated in the
// loop from the LCG seeded 3630 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state
// / 65536 -- continuing across
// queries. Per query the draws are
// the 100000 characters ('a' + draw
// % 26), then the 26 nums entries
// (1 + draw % 25), then t
// (1000000000 - draw % 1000000), so
// every query runs the full binary
// exponentiation at about thirty
// matrix multiplications.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + got) %
// 1000000007 and prints "6 cases:
// checksum N".
//

fn mat_mul(a: &[[i64; 26]; 26],
        b: &[[i64; 26]; 26])
        -> [[i64; 26]; 26] {
    let mut c = [[0i64; 26]; 26];
    for i in 0..26 {
        let mut row = [0i64; 26];
        let mut since = 0;
        for j in 0..26 {
            let aij = a[i][j];
            if aij != 0 {
                for k in 0..26 {
                    row[k] += aij * b[j][k];
                }
                since += 1;
                if since == 8 {
                    for k in 0..26 {
                        row[k] %= 1000000007;
                    }
                    since = 0;
                }
            }
        }
        for k in 0..26 {
            row[k] %= 1000000007;
        }
        c[i] = row;
    }
    c
}

fn length_after_transformations(s: &str,
        t: i64, nums: &[i64; 26]) -> i64 {
    let mut base = [[0i64; 26]; 26];
    let mut result = [[0i64; 26]; 26];
    for c in 0..26 {
        for j in 1..nums[c] + 1 {
            base[c][(c as i64 + j) as usize
                % 26] = 1;
        }
        result[c][c] = 1;
    }
    let mut e = t;
    while e > 0 {
        if e & 1 == 1 {
            result = mat_mul(&result, &base);
        }
        e >>= 1;
        if e > 0 {
            base = mat_mul(&base, &base);
        }
    }
    let mut cnt = [0i64; 26];
    for c in s.chars() {
        cnt[c as usize - 'a' as usize] += 1;
    }
    let mut ans: i64 = 0;
    for c in 0..26 {
        if cnt[c] != 0 {
            let mut row_sum: i64 = 0;
            for d in 0..26 {
                row_sum = (row_sum
                    + result[c][d])
                    % 1000000007;
            }
            ans = (ans + cnt[c] * row_sum)
                % 1000000007;
        }
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3630;
    let mut check: i64 = 0;
    for _q in 0..6 {
        let mut s = String::with_capacity(100000);
        for _i in 0..100000 {
            let r = next_random(&mut state);
            s.push((b'a' + (r % 26) as u8)
                as char);
        }
        let mut nums = [0i64; 26];
        for i in 0..26 {
            nums[i] = next_random(&mut state)
                % 25 + 1;
        }
        let t = 1000000000
            - next_random(&mut state) % 1000000;
        check = (check * 131
            + length_after_transformations(
                &s, t, &nums)) % 1000000007;
    }
    println!("6 cases: checksum {}", check);
}
