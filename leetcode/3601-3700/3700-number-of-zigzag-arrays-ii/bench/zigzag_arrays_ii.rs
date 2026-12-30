// Bench for LeetCode #3700: the star arm on 16
// cases generated in the loop. The LCG seeded
// 3700 -- state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continues across cases, and each case draws m
// uniform in 28..36 then n = 1000000000 - draw
// % 1000000, just below the n ceiling, with l =
// 1 and r = m. Each case runs the symmetry-
// reduced matrix exponentiation: the m by m
// matrix T[y][z] = 1 exactly when y + z > m -
// 1, applied to the length-2 up-count vector
// A[y] = y by binary exponentiation over n - 2,
// answering 2 * sum(A) modulo 1000000007;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "16 cases: checksum
// N".
//

fn mat_mul(a: &Vec<Vec<i64>>,
        b: &Vec<Vec<i64>>, m: usize)
        -> Vec<Vec<i64>> {
    let mut c = vec![vec![0i64; m]; m];
    for i in 0..m {
        let mut since = 0;
        for k in 0..m {
            let aik = a[i][k];
            if aik != 0 {
                for j in 0..m {
                    c[i][j] += aik * b[k][j];
                }
                since += 1;
                if since == 8 {
                    for j in 0..m {
                        c[i][j] %= 1000000007;
                    }
                    since = 0;
                }
            }
        }
        for j in 0..m {
            c[i][j] %= 1000000007;
        }
    }
    c
}

fn zigzag_arrays_ii(n: i64, l: i64, r: i64)
        -> i64 {
    let m = r - l + 1;
    if n <= 0 || m <= 0 {
        return 0;
    }
    if n == 1 {
        return m % 1000000007;
    }
    let mu = m as usize;
    let mut base = vec![vec![0i64; mu]; mu];
    for y in 0..m {
        for z in 0..m {
            if y + z > m - 1 {
                base[y as usize][z as usize] = 1;
            }
        }
    }
    let mut vec: Vec<i64> = (0..m).collect();
    let mut e = n - 2;
    while e > 0 {
        if e & 1 == 1 {
            let mut next = vec![0i64; mu];
            for i in 0..mu {
                let mut acc: i64 = 0;
                for k in 0..mu {
                    acc = (acc
                        + base[i][k] * vec[k])
                        % 1000000007;
                }
                next[i] = acc;
            }
            vec = next;
        }
        e >>= 1;
        if e > 0 {
            base = mat_mul(&base, &base, mu);
        }
    }
    let mut total: i64 = 0;
    for y in 0..mu {
        total = (total + vec[y]) % 1000000007;
    }
    (2 * total) % 1000000007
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
    let mut state: i64 = 3700;
    let mut check: i64 = 0;
    for _case in 0..16 {
        let m = 28 + next_random(&mut state) % 9;
        let n = 1000000000
            - next_random(&mut state) % 1000000;
        check = fold(check,
            zigzag_arrays_ii(n, 1, m));
    }
    println!("16 cases: checksum {}", check);
}
