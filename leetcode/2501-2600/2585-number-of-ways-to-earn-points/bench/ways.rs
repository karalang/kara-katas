// LeetCode #2585: Number of Ways to Earn Points -- the ★ arm in Rust,
// benched: the same bounded knapsack and the same workload as ways.kara.

const MOD: i64 = 1000000007;

fn ways_to_reach_target(target: i64, types: &[(i64, i64)]) -> i64 {
    let mut ways = vec![0i64; target as usize + 1];
    ways[0] = 1;
    for &(count, marks) in types {
        for t in (1..target + 1).rev() {
            let mut j = 1;
            while j <= count && j * marks <= t {
                ways[t as usize] = (ways[t as usize] + ways[(t - j * marks) as usize]) % MOD;
                j += 1;
            }
        }
    }
    ways[target as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(seed: &mut i64) -> (i64, i64) {
    let c = next_random(seed) % 50 + 1;
    (c, next_random(seed) % 50 + 1)
}

fn main() {
    let mut seed = 2585;
    let mut sets: Vec<Vec<(i64, i64)>> = Vec::new();
    for _ in 0..4 {
        sets.push((0..50).map(|_| draw(&mut seed)).collect());
    }
    let count = sets.len();
    let mut check: i64 = 0;
    for pass in 0..10i64 {
        for s in 0..count {
            let at = (next_random(&mut seed) % 50) as usize;
            sets[s][at] = draw(&mut seed);
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            let target = next_random(&mut seed) % 501 + 500;
            check = (check * 31 + ways_to_reach_target(target, &sets[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("10 passes over 4 sets of 50 types, targets to 1000: checksum {}", check);
}
