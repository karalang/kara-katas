// LeetCode #3100 bench -- the ★ arm's mirror: only the empties matter;
// while they reach the rate, trade for a full bottle, drink it and raise
// the rate.

fn max_bottles_drunk(num_bottles: i64, num_exchange: i64) -> i64 {
    let mut drunk = num_bottles;
    let mut empty = num_bottles;
    let mut rate = num_exchange;
    while empty >= rate {
        empty -= rate;
        rate += 1;
        drunk += 1;
        empty += 1;
    }
    drunk
}

fn main() {
    let count: i64 = 64000;
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for x in 1..count + 1 {
        let drunk = max_bottles_drunk(25 * x, 1 + x % 100);
        total += drunk;
        check = (check * 31 + drunk) % 1000000007;
    }
    println!("{} pairs up to {} bottles: drunk {}, checksum {}", count, 25 * count, total, check);
}
