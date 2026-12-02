// LeetCode #3155 -- the ★ arm in Rust: x upgrades fit exactly when
// x (upgrade + sell) <= money + count sell, so the most is that quotient,
// and never more than the servers there are.

fn max_upgrades(count: &[i64], upgrade: &[i64], sell: &[i64], money: &[i64]) -> Vec<i64> {
    (0..count.len())
        .map(|i| {
            let fits = (money[i] + count[i] * sell[i]) / (upgrade[i] + sell[i]);
            fits.min(count[i])
        })
        .collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(n: usize, top: i64, seed: &mut i64) -> Vec<i64> {
    (0..n)
        .map(|_| {
            let a = next_random(seed);
            let b = next_random(seed);
            1 + (a * 32768 + b) % top
        })
        .collect()
}

fn main() {
    let mut seed = 3155i64;
    let cases: Vec<Vec<Vec<i64>>> = [100000i64, 10000, 1000, 100]
        .iter()
        .map(|&top| (0..4).map(|_| draw(100000, top, &mut seed)).collect())
        .collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..30 {
        for set in cases.iter() {
            for &a in max_upgrades(&set[0], &set[1], &set[2], &set[3]).iter() {
                total += a;
                check = (check * 31 + a) % 1000000007;
            }
        }
    }
    println!("4 sets of 100000 centres, 30 rounds: {} upgrades, checksum {}", total, check);
}
