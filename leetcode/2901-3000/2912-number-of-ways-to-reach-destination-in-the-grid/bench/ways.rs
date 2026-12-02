// LeetCode #2912: Number of Ways to Reach Destination in the Grid -- the
// bench's Rust mirror (see ways.kara).

const MOD: i64 = 1000000007;

fn number_of_ways(n: i64, m: i64, k: i64, source: [i64; 2], dest: [i64; 2]) -> i64 {
    let same_row = source[0] == dest[0];
    let same_col = source[1] == dest[1];
    let mut at = (same_row && same_col) as i64;
    let mut row = (same_row && !same_col) as i64;
    let mut col = (same_col && !same_row) as i64;
    let mut other = (!same_row && !same_col) as i64;
    for _ in 0..k {
        let next_at = (row + col) % MOD;
        let next_row = (at * (m - 1) + row * (m - 2) + other) % MOD;
        let next_col = (at * (n - 1) + col * (n - 2) + other) % MOD;
        let next_other = (row * (n - 1) + col * (m - 1) + other * (n + m - 4)) % MOD;
        at = next_at;
        row = next_row;
        col = next_col;
        other = next_other;
    }
    at
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, k) = (200, 100000i64);
    let mut seed = 2912i64;
    let mut cases: Vec<(i64, i64, [i64; 2], [i64; 2])> = Vec::new();
    for _ in 0..count {
        let a = next_random(&mut seed);
        let n = 2 + (a * 32768 + next_random(&mut seed)) % 999999999;
        let a = next_random(&mut seed);
        let m = 2 + (a * 32768 + next_random(&mut seed)) % 999999999;
        let source = [1 + next_random(&mut seed) % n, 1 + next_random(&mut seed) % m];
        let dest_row = if next_random(&mut seed) % 3 == 0 { source[0] } else { 1 + next_random(&mut seed) % n };
        let dest_col = if next_random(&mut seed) % 3 == 0 { source[1] } else { 1 + next_random(&mut seed) % m };
        cases.push((n, m, source, [dest_row, dest_col]));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for &(n, m, source, dest) in cases.iter() {
        let ways = number_of_ways(n, m, k, source, dest);
        total = (total + ways) % MOD;
        check = (check * 31 + ways) % MOD;
    }
    println!("{count} cases of {k} moves: ways total {total}, checksum {check}");
}
