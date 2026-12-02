// LeetCode #2580: Count Ways to Group Overlapping Ranges -- the ★ arm's
// sweep over the ranges sorted by start, benched; mirrors groups.kara.

const MOD: i64 = 1000000007;

fn count_ways(ranges: &[(i64, i64)]) -> i64 {
    let mut sorted = ranges.to_vec();
    sorted.sort();
    let mut ways = 1;
    let mut reach = -1;
    for &(start, end) in &sorted {
        if start > reach {
            ways = ways * 2 % MOD;
        }
        reach = reach.max(end);
    }
    ways
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(seed: &mut i64) -> (i64, i64) {
    let hi = next_random(seed);
    let start = (hi * 32768 + next_random(seed)) % 1000000000;
    (start, (start + next_random(seed) * 32768 % 20000).min(1000000000))
}

fn main() {
    let mut seed = 2580;
    let mut sets: Vec<Vec<(i64, i64)>> = Vec::new();
    for _ in 0..20 {
        sets.push((0..50000).map(|_| draw(&mut seed)).collect());
    }
    let count = sets.len();
    let mut check: i64 = 0;
    for pass in 0..10i64 {
        for s in 0..count {
            let at = (next_random(&mut seed) % 50000) as usize;
            sets[s][at] = draw(&mut seed);
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + count_ways(&sets[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("10 passes over 20 sets of 50000 ranges: checksum {}", check);
}
