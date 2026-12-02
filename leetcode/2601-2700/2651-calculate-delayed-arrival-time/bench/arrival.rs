// LeetCode #2651: Calculate Delayed Arrival Time -- the ★ arm in Rust,
// benched: the hours added and the day's 24 taken off by a remainder,
// asked of every flight in a board, and the same workload as
// arrival.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn find_delayed_arrival_time(arrival: i64, delayed: i64) -> i64 {
    (arrival + delayed) % 24
}

fn main() {
    let n = 1000000i64;
    let mut seed = 2651i64;
    let mut arrivals: Vec<i64> = Vec::new();
    let mut delays: Vec<i64> = Vec::new();
    for _ in 0..n {
        arrivals.push(next_random(&mut seed) % 23 + 1);
        delays.push(next_random(&mut seed) % 24 + 1);
    }
    let mut check: i64 = 0;
    for pass in 0..200i64 {
        for _ in 0..100 {
            let hi = next_random(&mut seed);
            let i = ((hi * 32768 + next_random(&mut seed)) % n) as usize;
            delays[i] = next_random(&mut seed) % 24 + 1;
        }
        let mut total = 0i64;
        for i in 0..n as usize {
            total += find_delayed_arrival_time(arrivals[i], delays[i]);
        }
        check = (check * 1009 + total + pass) % 1000000007;
    }
    println!("200 passes over 1000000 flights: checksum {}", check);
}
