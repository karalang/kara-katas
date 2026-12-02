// LeetCode #2928: Distribute Candies Among Children I -- the bench's
// Rust mirror (see candies.kara).

fn distribute_candies(n: i64, limit: i64) -> i64 {
    let mut ways = 0;
    for a in 0..=n.min(limit) {
        for b in 0..=(n - a).min(limit) {
            if n - a - b <= limit {
                ways += 1;
            }
        }
    }
    ways
}

fn main() {
    let rounds = 300i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for n in 1..=50 {
            for limit in 1..=50 {
                check = (check * 31 + distribute_candies(n, limit) + round) % 1000000007;
            }
        }
    }
    println!("2500 cases, {rounds} rounds: checksum {check}");
}
