// LeetCode #2345 bench -- Rust: the star arm (base intervals
// sorted by left edge ascending, right edge descending, a stack
// of furthest-reaching right edges deciding visibility) on 100
// cases of 5000 peaks from the LCG, x and y in 1..20000.

fn visible_mountains(peaks: &[Vec<i64>]) -> i64 {
    let mut intervals: Vec<(i64, i64)> = peaks
        .iter()
        .map(|p| (p[0] - p[1], -(p[0] + p[1])))
        .collect();
    intervals.sort();
    let mut stack: Vec<i64> = Vec::new();
    let mut count = 0i64;
    for i in 0..intervals.len() {
        let right = -intervals[i].1;
        let duplicate = (i + 1 < intervals.len() && intervals[i + 1] == intervals[i])
            || (i > 0 && intervals[i - 1] == intervals[i]);
        if stack.is_empty() || right > stack[stack.len() - 1] {
            stack.push(right);
            if !duplicate {
                count += 1;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2345;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let mut peaks: Vec<Vec<i64>> = Vec::new();
        for _ in 0..5000 {
            let x = 1 + next_random(&mut seed) % 20000;
            let y = 1 + next_random(&mut seed) % 20000;
            peaks.push(vec![x, y]);
        }
        let got = visible_mountains(&peaks);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 cases of 5000 peaks: checksum {}", check);
}
