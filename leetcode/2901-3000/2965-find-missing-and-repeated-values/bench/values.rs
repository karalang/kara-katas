// LeetCode #2965: Find Missing and Repeated Values -- Rust mirror of
// values.kara (★): a count for every value from 1 to n^2; the repeated
// one is counted twice and the missing one never.

fn find_missing_and_repeated_values(grid: &[Vec<i64>]) -> [i64; 2] {
    let n = grid.len();
    let mut seen = vec![0i64; n * n + 1];
    for row in grid {
        for &x in row {
            seen[x as usize] += 1;
        }
    }
    let mut answer = [0i64, 0];
    for v in 1..n * n + 1 {
        if seen[v] == 2 {
            answer[0] = v as i64;
        } else if seen[v] == 0 {
            answer[1] = v as i64;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(n: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    let mut values: Vec<i64> = (1..n * n + 1).collect();
    for i in (1..n * n).rev() {
        let j = next_random(seed) % (i + 1);
        values.swap(i as usize, j as usize);
    }
    let gone = next_random(seed) % (n * n);
    let twice = (gone + 1 + next_random(seed) % (n * n - 1)) % (n * n);
    values[gone as usize] = values[twice as usize];
    let n = n as usize;
    (0..n).map(|r| values[r * n..r * n + n].to_vec()).collect()
}

fn main() {
    let (count, rounds) = (2000, 5i64);
    let mut seed = 2965i64;
    let grids: Vec<Vec<Vec<i64>>> = (0..count).map(|_| draw(50, &mut seed)).collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for grid in grids.iter() {
            let found = find_missing_and_repeated_values(grid);
            check = (check * 31 + found[0] * 101 + found[1] + round) % 1000000007;
        }
    }
    println!("{count} grids of 50 x 50, {rounds} rounds: checksum {check}");
}
