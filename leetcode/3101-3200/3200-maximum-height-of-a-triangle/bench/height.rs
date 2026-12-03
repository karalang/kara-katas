// Mirror of height.kara (the ★ arm) and its bench.

fn build(first: i64, second: i64) -> i64 {
    let mut have = [first, second];
    let mut row: i64 = 1;
    while have[((row - 1) % 2) as usize] >= row {
        have[((row - 1) % 2) as usize] -= row;
        row += 1;
    }
    row - 1
}

fn max_height_of_triangle(red: i64, blue: i64) -> i64 {
    build(red, blue).max(build(blue, red))
}

fn main() {
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..2 {
        for red in 1..=650 {
            for blue in 1..=650 {
                let h = max_height_of_triangle(red, blue);
                total += h;
                check = (check * 31 + h) % 1000000007;
            }
        }
    }
    println!("every pair of 1 to 650 balls, 2 rounds: height sum {}, checksum {}", total, check);
}
