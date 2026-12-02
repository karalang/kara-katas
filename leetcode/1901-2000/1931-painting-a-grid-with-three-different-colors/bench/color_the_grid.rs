// LeetCode #1931: Painting a Grid With Three Different Colors -- bench: the
// ★ arm, 480 calls of 4 or 5 rows and 500 to 1000 columns

const MOD: i64 = 1000000007;

fn columns(m: i64) -> Vec<Vec<i64>> {
    let mut out = Vec::new();
    let mut total = 1;
    for _ in 0..m {
        total *= 3;
    }
    for code in 0..total {
        let mut cells = Vec::new();
        let mut rest = code;
        for _ in 0..m {
            cells.push(rest % 3);
            rest /= 3;
        }
        if (1..m as usize).all(|r| cells[r] != cells[r - 1]) {
            out.push(cells);
        }
    }
    out
}

fn color_the_grid(m: i64, n: i64) -> i64 {
    let cols = columns(m);
    let k = cols.len();
    let fits: Vec<Vec<bool>> = (0..k).map(|a| (0..k).map(|b| (0..m as usize).all(|r| cols[a][r] != cols[b][r])).collect()).collect();
    let mut ways = vec![1i64; k];
    for _ in 1..n {
        let mut next = vec![0i64; k];
        for a in 0..k {
            for b in 0..k {
                if fits[a][b] {
                    next[b] = (next[b] + ways[a]) % MOD;
                }
            }
        }
        ways = next;
    }
    ways.iter().fold(0, |s, w| (s + w) % MOD)
}

fn main() {
    let mut check: i64 = 0;
    for i in 0..480i64 {
        let m = 4 + (check + i) % 2;
        let n = 500 + (check + 7 * i) % 501;
        check = (check * 31 + color_the_grid(m, n)) % 1000000007;
    }
    println!("480 calls: checksum {}", check);
}
