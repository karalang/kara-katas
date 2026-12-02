// LeetCode #1981 bench: ten 30 x 30 matrices of values from 1 to 70, each
// with a target from 1 to 800, drawn once; then 300 calls of the ★ arm,
// each on the matrix the checksum so far picks.

fn minimize_the_difference(mat: &[Vec<i64>], target: i64) -> i64 {
    // the sums reachable with one value from each row so far, as a list of
    // flags up to the largest possible sum, 70 rows of 70; each row's
    // flags made from the last row's, every reachable sum plus every value
    let most = 70 * 70;
    let mut reach = vec![false; most + 1];
    reach[0] = true;
    for row in mat {
        let mut next = vec![false; most + 1];
        for s in 0..most + 1 {
            if reach[s] {
                for &v in row {
                    if s + v as usize <= most {
                        next[s + v as usize] = true;
                    }
                }
            }
        }
        reach = next;
    }
    let mut best = i64::MAX;
    for s in 0..most + 1 {
        if reach[s] {
            best = best.min((s as i64 - target).abs());
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1981;
    let mut mats: Vec<Vec<Vec<i64>>> = Vec::new();
    let mut targets: Vec<i64> = Vec::new();
    for _ in 0..10 {
        let mat: Vec<Vec<i64>> = (0..30).map(|_| (0..30).map(|_| 1 + next_random(&mut seed) % 70).collect()).collect();
        mats.push(mat);
        targets.push(1 + next_random(&mut seed) % 800);
    }
    let mut check: i64 = 0;
    for _ in 0..300 {
        let k = (check % 10) as usize;
        check = (check * 31 + minimize_the_difference(&mats[k], targets[k]) + 1) % 1000000007;
    }
    println!("300 calls: checksum {}", check);
}
