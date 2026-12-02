// LeetCode #2960: Count Tested Devices After Test Operations -- Rust
// mirror of tested.kara (★): a running count, each device tested when
// its battery is above the number tested before it.

fn count_tested_devices(battery: &[i64]) -> i64 {
    let mut tested = 0i64;
    for &b in battery {
        if b > tested {
            tested += 1;
        }
    }
    tested
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (100000, 3i64);
    let mut seed = 2960i64;
    let cases: Vec<Vec<i64>> = (0..count).map(|_| (0..100).map(|_| next_random(&mut seed) % 101).collect()).collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for battery in &cases {
            check = (check * 31 + count_tested_devices(battery) + round) % 1000000007;
        }
    }
    println!("{count} rows of 100 devices, {rounds} rounds: checksum {check}");
}
