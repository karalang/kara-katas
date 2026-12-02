// LeetCode #1997: First Day Where You Have Been in All the Rooms -- bench,
// the ★ arm in Rust

const MOD: i64 = 1_000_000_007;

fn first_day_been_in_all_rooms(next_visit: &[i64]) -> i64 {
    let n = next_visit.len();
    let mut first = vec![0i64; n];
    for i in 0..n - 1 {
        first[i + 1] = (2 * first[i] - first[next_visit[i] as usize] + 2 + MOD) % MOD;
    }
    first[n - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1997;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let visits: Vec<i64> = (0..100000i64).map(|i| next_random(&mut seed) % (i + 1)).collect();
        lists.push(visits);
    }
    let mut check: i64 = 0;
    for _ in 0..150 {
        check = (check * 31 + first_day_been_in_all_rooms(&lists[(check % 10) as usize])) % 1000000007;
    }
    println!("150 calls: checksum {}", check);
}
