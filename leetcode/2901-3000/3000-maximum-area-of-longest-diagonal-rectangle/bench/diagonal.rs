// LeetCode #3000: Maximum Area of Longest Diagonal Rectangle -- the
// bench twin of diagonal.kara: the diagonals compared squared, the area
// breaking a tie, in one pass.

fn area_of_max_diagonal(dimensions: &Vec<Vec<i64>>) -> i64 {
    let mut best_diagonal = 0;
    let mut best_area = 0;
    for d in dimensions {
        let diagonal = d[0] * d[0] + d[1] * d[1];
        let area = d[0] * d[1];
        if diagonal > best_diagonal || (diagonal == best_diagonal && area > best_area) {
            best_diagonal = diagonal;
            best_area = area;
        }
    }
    best_area
}

static mut SEED: i64 = 3000;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (20000, 50i64);
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        cases.push((0..100).map(|_| vec![1 + next_random() % 100, 1 + next_random() % 100]).collect());
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for dimensions in &cases {
            check = (check * 31 + area_of_max_diagonal(dimensions) + round) % 1000000007;
        }
    }
    println!("{} lists of 100 rectangles, {} rounds: checksum {}", count, rounds, check);
}
