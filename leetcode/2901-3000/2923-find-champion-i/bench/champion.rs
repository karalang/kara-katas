// LeetCode #2923: Find Champion I -- the bench's Rust mirror (see
// champion.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn find_champion(grid: &[Vec<i64>]) -> i64 {
    let n = grid.len() as i64;
    for (i, row) in grid.iter().enumerate() {
        if row.iter().sum::<i64>() == n - 1 {
            return i as i64;
        }
    }
    -1
}

fn main() {
    let (count, rounds, n) = (2000, 50i64, 100usize);
    let mut seed = 2923i64;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let mut strength: Vec<usize> = (0..n).collect();
        for i in (1..n).rev() {
            let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
            strength.swap(i, j);
        }
        cases.push((0..n).map(|i| (0..n).map(|j| if strength[i] > strength[j] { 1 } else { 0 }).collect()).collect());
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for grid in &cases {
            check = (check * 31 + find_champion(grid) + round) % 1000000007;
        }
    }
    println!("{count} tournaments of {n}, {rounds} rounds: checksum {check}");
}
