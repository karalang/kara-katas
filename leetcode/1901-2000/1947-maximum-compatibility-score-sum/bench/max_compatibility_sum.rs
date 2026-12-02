// LeetCode #1947 bench: ten surveys of 8 students, 8 mentors and 8
// questions built once, then 50000 calls of the ★ arm, each on the survey
// the checksum so far picks.

fn max_compatibility_sum(students: &[Vec<i64>], mentors: &[Vec<i64>]) -> i64 {
    // every pair's score counted once; then best[mask] is the most the
    // first popcount(mask) students can score with the mentors in mask
    let m = students.len();
    let n = students[0].len();
    let mut score = vec![vec![0i64; m]; m];
    for i in 0..m {
        for j in 0..m {
            for k in 0..n {
                if students[i][k] == mentors[j][k] {
                    score[i][j] += 1;
                }
            }
        }
    }
    let full = 1usize << m;
    let mut best = vec![0i64; full];
    for mask in 0..full {
        let i = mask.count_ones() as usize;
        if i == m {
            continue;
        }
        for j in 0..m {
            if mask & (1 << j) == 0 {
                let next = mask | (1 << j);
                best[next] = best[next].max(best[mask] + score[i][j]);
            }
        }
    }
    best[full - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_answers(seed: &mut i64) -> Vec<Vec<i64>> {
    (0..8).map(|_| (0..8).map(|_| next_random(seed) % 2).collect()).collect()
}

fn main() {
    let mut seed = 1947;
    let mut students = Vec::new();
    let mut mentors = Vec::new();
    for _ in 0..10 {
        students.push(random_answers(&mut seed));
        mentors.push(random_answers(&mut seed));
    }
    let mut check: i64 = 0;
    for _ in 0..50000 {
        let k = (check % 10) as usize;
        check = (check * 31 + max_compatibility_sum(&students[k], &mentors[k]) + 1) % 1000000007;
    }
    println!("50000 calls: checksum {}", check);
}
