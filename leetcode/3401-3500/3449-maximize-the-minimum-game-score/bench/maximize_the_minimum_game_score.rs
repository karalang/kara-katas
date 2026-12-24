// LeetCode #3449 bench -- Rust: the star arm
// (binary search on the answer, greedy left-to-
// right feasibility sweep) on 6 random cases from
// the LCG: 40000..50000 games, points
// 500000..1000000, m = 10^9. The checksum folds
// in each case's answer. Generation is inside
// the timed region.

fn feasible(points: &[i64], m: i64, x: i64) -> bool {
    if x <= 0 {
        return true;
    }
    let n = points.len();
    let mut moves: i64 = 0;
    let mut pre: i64 = 0;
    for i in 0..n {
        let need = (x + points[i] - 1) / points[i];
        let mut k = need - pre;
        if i + 1 < n && k < 1 {
            k = 1;
        }
        if k > 0 {
            moves += 2 * k - 1;
            if moves > m {
                return false;
            }
            pre = k - 1;
        } else {
            pre = 0;
        }
    }
    moves <= m
}

fn maximize_the_minimum_game_score(points: &[i64], m: i64) -> i64 {
    let mut biggest: i64 = 0;
    for &p in points {
        if p > biggest {
            biggest = p;
        }
    }
    let mut lo: i64 = 0;
    let mut hi: i64 = m * biggest;
    while lo < hi {
        let mid = lo + (hi - lo + 1) / 2;
        if feasible(points, m, mid) {
            lo = mid;
        } else {
            hi = mid - 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3449;
    let mut check: i64 = 0;
    for _case in 0..6 {
        let n = 40000 + next_random(&mut seed) % 10001;
        let mut points: Vec<i64> = Vec::new();
        for _i in 0..n {
            points.push(500000 + next_random(&mut seed) % 500001);
        }
        check = (check * 131 + maximize_the_minimum_game_score(&points, 1000000000)) % 1000000007;
    }
    println!("6 queries: checksum {}", check);
}
