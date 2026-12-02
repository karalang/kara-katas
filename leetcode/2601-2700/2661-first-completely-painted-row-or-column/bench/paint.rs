// LeetCode #2661: First Completely Painted Row or Column -- the ★ arm in
// Rust, benched: each number's row and column looked up from where it
// sits, a count per row and per column, the same workload as paint.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> usize {
    let a = next_random(seed);
    let b = next_random(seed);
    ((a * 32768 + b) % n) as usize
}

fn shuffled(seed: &mut i64, k: i64) -> Vec<i64> {
    let mut p: Vec<i64> = (1..k + 1).collect();
    for i in (1..k as usize).rev() {
        let j = place(seed, i as i64 + 1);
        p.swap(i, j);
    }
    p
}

fn first_complete_index(arr: &[i64], mat: &[Vec<i64>]) -> i64 {
    let m = mat.len();
    let n = mat[0].len();
    let mut where_at = vec![(0usize, 0usize); m * n + 1];
    for r in 0..m {
        for c in 0..n {
            where_at[mat[r][c] as usize] = (r, c);
        }
    }
    let mut rows = vec![0usize; m];
    let mut cols = vec![0usize; n];
    for i in 0..arr.len() {
        let (r, c) = where_at[arr[i] as usize];
        rows[r] += 1;
        cols[c] += 1;
        if rows[r] == n || cols[c] == m {
            return i as i64;
        }
    }
    -1
}

fn main() {
    let side = 500usize;
    let cells = side * side;
    let mut seed = 2661i64;
    let flat = shuffled(&mut seed, cells as i64);
    let mat: Vec<Vec<i64>> = (0..side).map(|r| flat[r * side..(r + 1) * side].to_vec()).collect();
    let mut arr = shuffled(&mut seed, cells as i64);
    let mut check: i64 = 0;
    for pass in 0..80i64 {
        for _ in 0..1000 {
            let i = place(&mut seed, cells as i64);
            let j = place(&mut seed, cells as i64);
            arr.swap(i, j);
        }
        let answer = first_complete_index(&arr, &mat);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    println!("80 passes over a 500 by 500 grid: checksum {}", check);
}
