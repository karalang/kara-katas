// LeetCode #3273 -- the bench, in Rust, the same as damage.kara: the
// enemies' indices sorted by damage per second of Bob's attacks,
// compared cross-multiplied, then each charged for the seconds that pass
// before it falls.

fn min_damage(power: i64, damage: &[i64], health: &[i64]) -> i64 {
    let n = damage.len();
    let time: Vec<i64> = health.iter().map(|&h| (h + power - 1) / power).collect();
    let mut order: Vec<usize> = (0..n).collect();
    order.sort_by(|&a, &b| (damage[b] * time[a]).cmp(&(damage[a] * time[b])));
    let mut elapsed = 0i64;
    let mut total = 0i64;
    for &i in &order {
        elapsed += time[i];
        total += damage[i] * elapsed;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100000 enemies, the constraints' most, damage and health from 1 to
    // 10^4, fought with 12 powers from 1 to 10^4, all drawn before any
    // is answered
    let mut seed = 3273;
    let damage: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 10000).collect();
    let health: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 10000).collect();
    let powers = [1i64, 2, 3, 5, 8, 13, 37, 100, 271, 1000, 4096, 10000];
    let mut total = 0i64;
    let mut check = 0i64;
    for &power in &powers {
        let answer = min_damage(power, &damage, &health);
        total += answer % 1000000007;
        check = (check * 31 + answer) % 1000000007;
    }
    println!("100000 enemies, 12 powers: damage sum mod p {}, checksum {}", total, check);
}
