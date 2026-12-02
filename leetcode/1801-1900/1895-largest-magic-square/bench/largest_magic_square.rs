// LeetCode #1895: Largest Magic Square -- the bench in Rust: the same ★
// algorithm and workload as largest_magic_square.kara.

fn largest_magic_square(grid: &[Vec<i64>]) -> i64 {
    let m = grid.len();
    let n = grid[0].len();
    let mut row = vec![vec![0i64; n + 1]; m + 1];
    let mut col = vec![vec![0i64; n + 1]; m + 1];
    let mut down = vec![vec![0i64; n + 2]; m + 1];
    let mut up = vec![vec![0i64; n + 2]; m + 1];
    for i in 0..m {
        for j in 0..n {
            let v = grid[i][j];
            row[i + 1][j + 1] = row[i + 1][j] + v;
            col[i + 1][j + 1] = col[i][j + 1] + v;
            down[i + 1][j + 1] = down[i][j] + v;
            up[i + 1][j + 1] = up[i][j + 2] + v;
        }
    }
    let mut k = m.min(n);
    while k > 1 {
        for i in 0..m - k + 1 {
            for j in 0..n - k + 1 {
                let target = down[i + k][j + k] - down[i][j];
                let mut magic = up[i + k][j + 1] - up[i][j + k + 1] == target;
                for d in 0..k {
                    if !magic {
                        break;
                    }
                    magic = row[i + d + 1][j + k] - row[i + d + 1][j] == target
                        && col[i + k][j + d + 1] - col[i][j + d + 1] == target;
                }
                if magic {
                    return k as i64;
                }
            }
        }
        k -= 1;
    }
    1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1895i64;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..20 {
        let g: Vec<Vec<i64>> = (0..50)
            .map(|_| (0..50).map(|_| 1 + next_random(&mut seed) % 2).collect())
            .collect();
        cases.push(g);
    }
    let mut check: i64 = 0;
    for call in 0..2000i64 {
        let g = &cases[((check * 7 + call) % 20) as usize];
        check = (check * 31 + largest_magic_square(g)) % 1000000007;
    }
    println!("2000 calls: checksum {}", check);
}
