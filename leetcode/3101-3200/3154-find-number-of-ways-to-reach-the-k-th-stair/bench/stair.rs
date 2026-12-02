// LeetCode #3154 -- the ★ arm in Rust: a path ends on k after j ups
// exactly when it took 2^j - k downs, C(j + 1, m) ways, read from a table
// of Pascal's triangle.

fn ways_to_reach_stair(k: i64) -> i64 {
    let mut pascal: Vec<Vec<i64>> = Vec::new();
    for r in 0..33usize {
        let mut row = vec![1i64; r + 1];
        for c in 1..r {
            row[c] = pascal[r - 1][c - 1] + pascal[r - 1][c];
        }
        pascal.push(row);
    }
    let mut ways = 0;
    for j in 0..32i64 {
        let downs = (1i64 << j) - k;
        if downs >= 0 && downs <= j + 1 {
            ways += pascal[(j + 1) as usize][downs as usize];
        }
    }
    ways
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3154i64;
    let stairs: Vec<i64> = (0..20000)
        .map(|_| {
            if next_random(&mut seed) % 2 == 0 {
                let j = next_random(&mut seed) % 30;
                (1i64 << j) - next_random(&mut seed) % (j + 2)
            } else {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                (a * 32768 + b) % 1000000001
            }
        })
        .collect();
    let mut ways = 0i64;
    let mut check = 0i64;
    for _ in 0..6 {
        for &k in stairs.iter() {
            let w = ways_to_reach_stair(k);
            ways += w;
            check = (check * 31 + w) % 1000000007;
        }
    }
    println!("20000 stairs, 6 rounds: {} ways, checksum {}", ways, check);
}
