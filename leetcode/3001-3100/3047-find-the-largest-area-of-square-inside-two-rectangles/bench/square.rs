// LeetCode #3047 -- the bench twin of square.kara in Rust.
fn largest_square_area(bottom_left: &[Vec<i64>], top_right: &[Vec<i64>]) -> i64 {
    let n = bottom_left.len();
    let mut side = 0;
    for i in 0..n {
        for j in i + 1..n {
            let width = top_right[i][0].min(top_right[j][0]) - bottom_left[i][0].max(bottom_left[j][0]);
            let height = top_right[i][1].min(top_right[j][1]) - bottom_left[i][1].max(bottom_left[j][1]);
            side = side.max(width.min(height));
        }
    }
    side * side
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (10, 1000, 3);
    let mut seed = 3047;
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<Vec<i64>>)> = Vec::new();
    for _ in 0..count {
        let mut bottom_left = Vec::new();
        let mut top_right = Vec::new();
        for _ in 0..size {
            let a = 1 + next_random(&mut seed) % 5000;
            let b = 1 + next_random(&mut seed) % 5000;
            let c = a + 1 + next_random(&mut seed) % 5000;
            let d = b + 1 + next_random(&mut seed) % 5000;
            bottom_left.push(vec![a, b]);
            top_right.push(vec![c, d]);
        }
        cases.push((bottom_left, top_right));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (bottom_left, top_right) in cases.iter() {
            check = (check * 31 + largest_square_area(bottom_left, top_right) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} sets of {} rectangles, {} rounds: checksum {}", count, size, rounds, check);
}
