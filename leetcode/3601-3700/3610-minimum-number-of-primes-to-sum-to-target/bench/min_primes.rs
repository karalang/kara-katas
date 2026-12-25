// Bench for LeetCode #3610: the star
// arm on 500 queries generated in the
// loop from the LCG seeded 3610 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// Each query draws n uniform in
// 1..1000 and then m uniform in
// 1..1000, so the sieve and the
// unbounded- knapsack DP run at
// ceiling scale with the usable-prime
// count min(m, pi(n)) varying per
// query. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans + 1) % 1000000007 and
// prints "500 cases: checksum N".
//

fn min_primes(n: i64, m: i64) -> i64 {
    let mut is_prime: Vec<bool> =
        vec![true; (n + 1) as usize];
    is_prime[0] = false;
    is_prime[1] = false;
    let mut p: i64 = 2;
    while p * p <= n {
        if is_prime[p as usize] {
            let mut j = p * p;
            while j <= n {
                is_prime[j as usize] = false;
                j += p;
            }
        }
        p += 1;
    }
    let inf: i64 = 1000000;
    let mut dp: Vec<i64> =
        vec![inf; (n + 1) as usize];
    dp[0] = 0;
    let mut taken: i64 = 0;
    let mut q: i64 = 2;
    while q <= n && taken < m {
        if is_prime[q as usize] {
            taken += 1;
            for s in q..=n {
                if dp[(s - q) as usize] + 1
                        < dp[s as usize] {
                    dp[s as usize] =
                        dp[(s - q) as usize] + 1;
                }
            }
        }
        q += 1;
    }
    if dp[n as usize] >= inf {
        return -1;
    }
    dp[n as usize]
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3610;
    let mut check: i64 = 0;
    for _i in 0..500 {
        let n = 1
            + next_random(&mut state) % 1000;
        let m = 1
            + next_random(&mut state) % 1000;
        let ans = min_primes(n, m);
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    println!("500 cases: checksum {}",
        check);
}
