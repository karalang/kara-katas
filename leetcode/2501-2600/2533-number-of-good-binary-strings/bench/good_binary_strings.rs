// LeetCode #2533 bench -- Rust: the star arm (rolling
// ring of counts) on 30 random cases from the LCG:
// max_length 50000..82767, min_length half of that plus
// up to 1023, both group sizes 1..64.

const MOD: i64 = 1000000007;

fn good_binary_strings(min_length: i64, max_length: i64, one_group: i64, zero_group: i64) -> i64 {
    if min_length < 1 || max_length < min_length || one_group < 1 || zero_group < 1 {
        return 0;
    }
    let w = one_group.max(zero_group) + 1;
    let mut dp = vec![0i64; w as usize];
    let mut ans = 0;
    for i in 0..=max_length {
        let mut ways = 0;
        if i == 0 {
            ways = 1;
        } else {
            if i >= one_group {
                ways += dp[((i - one_group) % w) as usize];
            }
            if i >= zero_group {
                ways += dp[((i - zero_group) % w) as usize];
            }
            ways %= MOD;
        }
        dp[(i % w) as usize] = ways;
        if i >= min_length {
            ans = (ans + ways) % MOD;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2533;
    let mut check: i64 = 0;
    for _ in 0..30 {
        let max_length = 50000 + next_random(&mut seed) % 32768;
        let min_length = max_length / 2 + next_random(&mut seed) % 1024;
        let one_group = 1 + next_random(&mut seed) % 64;
        let zero_group = 1 + next_random(&mut seed) % 64;
        let got = good_binary_strings(min_length, max_length, one_group, zero_group);
        check = (check * 131 + got) % MOD;
    }
    println!("30 random cases: checksum {}", check);
}
