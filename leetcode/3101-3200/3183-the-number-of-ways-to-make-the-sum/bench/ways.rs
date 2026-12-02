// Mirror of ways.kara's bench (the ★ arm).

const MOD: i64 = 1000000007;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn number_of_ways(n: usize) -> i64 {
    let mut ways: Vec<i64> = vec![0; n + 1];
    ways[0] = 1;
    for coin in [1usize, 2, 6] {
        for sum in coin..=n {
            ways[sum] = (ways[sum] + ways[sum - coin]) % MOD;
        }
    }
    let mut answer = ways[n];
    for fours in 1..=2 {
        if n >= 4 * fours {
            answer = (answer + ways[n - 4 * fours]) % MOD;
        }
    }
    answer
}

fn main() {
    let mut seed: i64 = 3183;
    let sums: Vec<i64> = (0..240).map(|_| 90000 + next_random(&mut seed) % 10001).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for &n in sums.iter() {
        let ways = number_of_ways(n as usize);
        total = (total + ways) % MOD;
        check = (check * 31 + ways) % MOD;
    }
    println!("240 sums from 90000 to 100000: ways sum {}, checksum {}", total, check);
}
