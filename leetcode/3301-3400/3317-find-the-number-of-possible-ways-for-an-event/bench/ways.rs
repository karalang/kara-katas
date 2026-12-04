// LeetCode #3317 -- the bench, in Rust, the same as ways.kara: used[j]
// counts the ways to send the performers so far to exactly j stages,
// picked in order; the next one joins one of the j or opens one of the
// x - j left, and the answer sums used[j] y^j.

const MOD: i64 = 1000000007;

fn number_of_ways(n: i64, x: i64, y: i64) -> i64 {
    let mut used = vec![0i64; (x + 1) as usize];
    used[0] = 1;
    for _ in 0..n {
        for j in (1..x + 1).rev() {
            let ju = j as usize;
            used[ju] = (used[ju] * j + used[ju - 1] * (x - j + 1)) % MOD;
        }
        used[0] = 0;
    }
    let mut total = 0i64;
    let mut power = 1i64;
    for j in 1..(x + 1) as usize {
        power = power * y % MOD;
        total = (total + used[j] * power) % MOD;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 80 events with n and x from 501 to 1000 and y from 1 to 1000, near
    // the constraints' most, all drawn before any is answered
    let mut seed = 3317i64;
    let mut events: Vec<(i64, i64, i64)> = Vec::new();
    for _ in 0..80 {
        let n = 501 + next_random(&mut seed) % 500;
        let x = 501 + next_random(&mut seed) % 500;
        let y = 1 + next_random(&mut seed) % 1000;
        events.push((n, x, y));
    }
    let mut check = 0i64;
    for &(n, x, y) in events.iter() {
        check = (check * 31 + number_of_ways(n, x, y)) % 1000000007;
    }
    println!("{} events: checksum {}", events.len(), check);
}
