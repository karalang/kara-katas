fn max_points(points: &[Vec<i64>]) -> i64 {
    let n = points[0].len();
    let mut dp: Vec<i64> = points[0].clone();
    let mut next: Vec<i64> = vec![0; n];
    for r in 1..points.len() {
        let mut run = dp[0];
        for c in 0..n {
            run = (run - 1).max(dp[c]);
            next[c] = run;
        }
        run = dp[n - 1];
        for c in (0..n).rev() {
            run = (run - 1).max(dp[c]);
            next[c] = next[c].max(run);
        }
        for c in 0..n {
            dp[c] = next[c] + points[r][c];
        }
    }
    *dp.iter().max().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1937;
    let mut grids: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..10 {
        let mut g: Vec<Vec<i64>> = Vec::new();
        for _ in 0..400 {
            let mut row: Vec<i64> = Vec::new();
            for _ in 0..250 {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                row.push((a * 32768 + b) % 100001);
            }
            g.push(row);
        }
        grids.push(g);
    }
    let mut check: i64 = 0;
    for _ in 0..500 {
        check = (check * 31 + max_points(&grids[(check % 10) as usize]) + 1) % 1000000007;
    }
    println!("500 calls: checksum {}", check);
}
