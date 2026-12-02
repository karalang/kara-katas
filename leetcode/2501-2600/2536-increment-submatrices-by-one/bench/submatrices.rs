// LeetCode #2536 bench, Rust: the ★ arm (a difference matrix, then its
// prefix sums) over 20 cases of n = 500 and 10000 queries, 30 passes.

fn range_add_queries(n: usize, queries: &[[usize; 4]]) -> Vec<Vec<i64>> {
    let mut diff = vec![vec![0i64; n + 1]; n + 1];
    for &[row1, col1, row2, col2] in queries {
        diff[row1][col1] += 1;
        diff[row1][col2 + 1] -= 1;
        diff[row2 + 1][col1] -= 1;
        diff[row2 + 1][col2 + 1] += 1;
    }
    let mut mat = vec![vec![0i64; n]; n];
    for i in 0..n {
        for j in 0..n {
            let above = if i > 0 { mat[i - 1][j] } else { 0 };
            let left = if j > 0 { mat[i][j - 1] } else { 0 };
            let corner = if i > 0 && j > 0 { mat[i - 1][j - 1] } else { 0 };
            mat[i][j] = diff[i][j] + above + left - corner;
        }
    }
    mat
}

fn main() {
    let mut seed: i64 = 2536;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        (seed / 65536) as usize
    };
    let mut cases: Vec<Vec<[usize; 4]>> = Vec::new();
    for _ in 0..20 {
        let mut queries = Vec::new();
        for _ in 0..10000 {
            let (a, b, c, d) = (next_random() % 500, next_random() % 500, next_random() % 500, next_random() % 500);
            queries.push([a.min(b), c.min(d), a.max(b), c.max(d)]);
        }
        cases.push(queries);
    }
    let mut check: i64 = 0;
    for pass in 0..30 {
        let start = (check % 20) as usize;
        for k in 0..20 {
            let mat = range_add_queries(500, &cases[(start + k) % 20]);
            let mut sum: i64 = 0;
            for row in &mat {
                for &v in row {
                    sum = (sum * 31 + v) % 1000000007;
                }
            }
            check = (check * 131 + sum + pass) % 1000000007;
        }
    }
    println!("30 passes over 20 cases of n = 500 and 10000 queries: checksum {}", check);
}
