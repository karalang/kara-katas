// LeetCode #2906: Construct Product Matrix -- the bench's Rust mirror
// (see product.kara).

const MOD: i64 = 12345;

fn construct_product_matrix(grid: &[Vec<i64>]) -> Vec<Vec<i64>> {
    let (n, m) = (grid.len(), grid[0].len());
    let mut answer = vec![vec![0i64; m]; n];
    let mut after = 1;
    for i in (0..n).rev() {
        for j in (0..m).rev() {
            answer[i][j] = after;
            after = after * (grid[i][j] % MOD) % MOD;
        }
    }
    let mut before = 1;
    for i in 0..n {
        for j in 0..m {
            answer[i][j] = answer[i][j] * before % MOD;
            before = before * (grid[i][j] % MOD) % MOD;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, cells) = (60usize, 5i64, 100000usize);
    let shapes = [1usize, 2, 10, 100, 1000, 100000];
    let mut seed = 2906i64;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for c in 0..count {
        let n = shapes[c % 6];
        let mut grid: Vec<Vec<i64>> = Vec::new();
        for _ in 0..n {
            let row: Vec<i64> = (0..cells / n)
                .map(|_| {
                    let a = next_random(&mut seed);
                    let x = 1 + 15 * ((a * 32768 + next_random(&mut seed)) % 66666666);
                    if x % 823 == 0 { x + 15 } else { x }
                })
                .collect();
            grid.push(row);
        }
        if c % 2 == 1 {
            grid[0][0] *= 3;
        }
        grids.push(grid);
    }
    let mut zeros = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for grid in grids.iter() {
            for row in construct_product_matrix(grid).iter() {
                for &x in row.iter() {
                    if x == 0 {
                        zeros += 1;
                    }
                    check = (check * 31 + x + round) % 1000000007;
                }
            }
        }
    }
    println!("{count} grids of {cells}, {rounds} rounds: {zeros} cells zero, checksum {check}");
}
