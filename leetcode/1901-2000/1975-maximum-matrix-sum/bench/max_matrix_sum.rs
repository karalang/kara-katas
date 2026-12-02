// LeetCode #1975 bench: ten 250 x 250 matrices of values from -10^5 to
// 10^5 drawn once; then 400 calls of the ★ arm, each on the matrix the
// checksum so far picks.

fn max_matrix_sum(matrix: &[Vec<i64>]) -> i64 {
    // a flip of two neighbours moves a minus sign anywhere, two at a time,
    // so every minus can be cleared but one when their count is odd; that
    // one is left on the smallest magnitude
    let mut total = 0;
    let mut negatives = 0;
    let mut smallest = i64::MAX;
    for row in matrix {
        for &x in row {
            total += x.abs();
            if x < 0 {
                negatives += 1;
            }
            smallest = smallest.min(x.abs());
        }
    }
    if negatives % 2 == 0 { total } else { total - 2 * smallest }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1975;
    let mut matrices: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..10 {
        let mut m = Vec::new();
        for _ in 0..250 {
            let mut row = Vec::new();
            for _ in 0..250 {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                row.push((a * 32768 + b) % 200001 - 100000);
            }
            m.push(row);
        }
        matrices.push(m);
    }
    let mut check: i64 = 0;
    for _ in 0..400 {
        check = (check * 31 + max_matrix_sum(&matrices[(check % 10) as usize])) % 1000000007;
    }
    println!("400 calls: checksum {}", check);
}
