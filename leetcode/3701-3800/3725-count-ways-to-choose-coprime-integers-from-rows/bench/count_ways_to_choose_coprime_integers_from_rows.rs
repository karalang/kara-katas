// Bench for LeetCode #3725: the star
// arm on 100 cases generated in the
// loop, each a 60x60 matrix with values
// in 1..150, from the LCG seeded 3725
// (state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536),
// continuing across cases. Each case
// runs the Mobius inclusion: dp[d] is
// the product over rows of that row's
// count of multiples of d, and the
// answer is mu(d) * dp[d] summed over
// d, modulo 1000000007. Generation is
// inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "100 cases: checksum N".
//
fn mobius(d: i64) -> i64 {
    let mut n = d;
    let mut cnt: i64 = 0;
    let mut p: i64 = 2;
    while p * p <= n {
        if n % p == 0 {
            cnt += 1;
            n /= p;
            if n % p == 0 {
                return 0;
            }
        }
        p += 1;
    }
    if n > 1 {
        cnt += 1;
    }
    if cnt % 2 == 1 {
        return -1;
    }
    1
}

fn count_coprime(mat: &[Vec<i64>]) -> i64 {
    let modv: i64 = 1000000007;
    let mut mx: i64 = 0;
    for row in mat {
        for &x in row {
            if x > mx {
                mx = x;
            }
        }
    }
    let mut dp = vec![1i64; (mx + 1) as usize];
    for row in mat {
        let mut freq =
            vec![0i64; (mx + 1) as usize];
        for &x in row {
            freq[x as usize] += 1;
        }
        for d in 1..=mx {
            let mut cnt: i64 = 0;
            let mut mult = d;
            while mult <= mx {
                cnt += freq[mult as usize];
                mult += d;
            }
            dp[d as usize] =
                dp[d as usize] * cnt % modv;
        }
    }
    let mut ans: i64 = 0;
    for d in 1..=mx {
        ans += mobius(d) * dp[d as usize];
    }
    ((ans % modv) + modv) % modv
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3725;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let mut mat: Vec<Vec<i64>> = Vec::new();
        for _r in 0..60 {
            let mut row: Vec<i64> = Vec::new();
            for _c in 0..60 {
                row.push(
                    1 + next_random(&mut seed)
                        % 150);
            }
            mat.push(row);
        }
        check = ((check * 131
            + count_coprime(&mat))
            % 1000000007 + 1000000007)
            % 1000000007;
    }
    println!("100 cases: checksum {}", check);
}
