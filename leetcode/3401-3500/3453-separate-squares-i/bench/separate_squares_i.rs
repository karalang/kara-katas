// LeetCode #3453 bench -- Rust: the star arm (binary search
// on the line height, 60 literal area-below passes per case)
// on 100 random cases from the LCG: 1000..2000 squares each,
// x and y in 0..999999, side in 1..1000. The checksum folds
// in each answer scaled to 5 decimals.

fn area_below(squares: &[Vec<i64>], line: f64) -> f64 {
    let mut below = 0.0;
    for s in squares {
        let side = s[2] as f64;
        let height = (line - s[1] as f64).max(0.0).min(side);
        below += side * height;
    }
    below
}

fn separate_squares_i(squares: &[Vec<i64>]) -> f64 {
    let mut total = 0.0;
    let mut lo = squares[0][1] as f64;
    let mut hi = (squares[0][1] + squares[0][2]) as f64;
    for s in squares {
        let side = s[2] as f64;
        total += side * side;
        lo = lo.min(s[1] as f64);
        hi = hi.max((s[1] + s[2]) as f64);
    }
    let half = total / 2.0;
    for _ in 0..60 {
        let mid = (lo + hi) / 2.0;
        if area_below(squares, mid) < half {
            lo = mid;
        } else {
            hi = mid;
        }
    }
    hi
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3453;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let n = 1000 + next_random(&mut seed) % 1001;
        let mut squares: Vec<Vec<i64>> = Vec::new();
        for _ in 0..n {
            let x = next_random(&mut seed) % 1000000;
            let y = next_random(&mut seed) % 1000000;
            let side = 1 + next_random(&mut seed) % 1000;
            squares.push(vec![x, y, side]);
        }
        let scaled = (separate_squares_i(&squares) * 100000.0 + 0.500001) as i64;
        check = (check * 131 + scaled) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
