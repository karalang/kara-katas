// LeetCode #1886: Determine Whether Matrix Can Be Obtained By Rotation -- the
// bench in Rust: the same ★ algorithm and workload as find_rotation.kara.

fn find_rotation(mat: &[Vec<i64>], target: &[Vec<i64>]) -> bool {
    let n = mat.len();
    let mut turns = [true; 4];
    for i in 0..n {
        for j in 0..n {
            let v = mat[i][j];
            if target[i][j] != v {
                turns[0] = false;
            }
            if target[j][n - 1 - i] != v {
                turns[1] = false;
            }
            if target[n - 1 - i][n - 1 - j] != v {
                turns[2] = false;
            }
            if target[n - 1 - j][i] != v {
                turns[3] = false;
            }
        }
    }
    turns.iter().any(|&t| t)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n = 10usize;
    let mut seed = 1886i64;
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<Vec<i64>>)> = Vec::new();
    for _ in 0..1000 {
        let mat: Vec<Vec<i64>> = (0..n)
            .map(|_| (0..n).map(|_| next_random(&mut seed) % 2).collect())
            .collect();
        let mut target = mat.clone();
        for _ in 0..next_random(&mut seed) % 4 {
            let mut r = vec![vec![0i64; n]; n];
            for i in 0..n {
                for j in 0..n {
                    r[j][n - 1 - i] = target[i][j];
                }
            }
            target = r;
        }
        if next_random(&mut seed) % 2 == 0 {
            let cell = (next_random(&mut seed) % (n * n) as i64) as usize;
            target[cell / n][cell % n] = 1 - target[cell / n][cell % n];
        }
        cases.push((mat, target));
    }
    let mut check: i64 = 0;
    for call in 0..1000000i64 {
        let (mat, target) = &cases[((check * 7 + call) % 1000) as usize];
        check = (check * 31 + if find_rotation(mat, target) { 2 } else { 1 }) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
