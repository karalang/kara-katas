// LeetCode #2545: Sort the Students by Their Kth Score -- the ★ arm's
// sort by the negated kth score, benched; mirrors students.kara.

fn sort_the_students(mut score: Vec<Vec<i64>>, k: usize) -> Vec<Vec<i64>> {
    score.sort_by_key(|row| -row[k]);
    score
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2545;
    let mut matrices: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..100 {
        let mut values: Vec<i64> = (1..5001).collect();
        for i in (1..5000usize).rev() {
            let hi = next_random(&mut seed);
            let j = ((hi * 32768 + next_random(&mut seed)) % (i as i64 + 1)) as usize;
            values.swap(i, j);
        }
        matrices.push((0..250).map(|r| (0..20).map(|c| values[r * 20 + c] * 20).collect()).collect());
    }
    let count = matrices.len();
    let mut check: i64 = 0;
    for pass in 0..200i64 {
        for a in 0..count {
            let x = (next_random(&mut seed) % 250) as usize;
            let y = (next_random(&mut seed) % 250) as usize;
            matrices[a].swap(x, y);
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            let k = (next_random(&mut seed) % 20) as usize;
            let rows = sort_the_students(matrices[(start + i) % count].clone(), k);
            for row in &rows {
                check = (check * 31 + row[0] * 7 + row[k] + pass) % 1000000007;
            }
        }
    }
    println!("200 passes over 100 matrices of 250 by 20: checksum {}", check);
}
