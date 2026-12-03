// Mirror of cake.kara (the ★ arm) and its bench.

fn minimum_cost(m: usize, n: usize, horizontal: &[i64], vertical: &[i64]) -> i64 {
    let mut rows = horizontal.to_vec();
    let mut cols = vertical.to_vec();
    rows.sort_by(|a, b| b.cmp(a));
    cols.sort_by(|a, b| b.cmp(a));
    let mut i = 0;
    let mut j = 0;
    let mut total = 0;
    while i < m - 1 || j < n - 1 {
        if j == n - 1 || (i < m - 1 && rows[i] >= cols[j]) {
            total += rows[i] * (j as i64 + 1);
            i += 1;
        } else {
            total += cols[j] * (i as i64 + 1);
            j += 1;
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn costs(count: usize, top: i64, seed: &mut i64) -> Vec<i64> {
    (0..count).map(|_| 1 + next_random(seed) % top).collect()
}

fn main() {
    let mut seed = 3219;
    let mut cakes: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..4 {
        let horizontal = costs(99999, 1000, &mut seed);
        let vertical = costs(99999, 1000, &mut seed);
        cakes.push((horizontal, vertical));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..10 {
        for (horizontal, vertical) in cakes.iter() {
            let cost = minimum_cost(100000, 100000, horizontal, vertical);
            total += cost;
            check = (check * 31 + cost) % 1000000007;
        }
    }
    println!("4 cakes of 100000 x 100000, 10 rounds: cost sum {}, checksum {}", total, check);
}
