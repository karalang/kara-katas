// Mirror of groups.kara (the ★ arm) and its bench.

fn number_of_alternating_groups(colors: &[i64]) -> i64 {
    let n = colors.len();
    let mut count = 0;
    for i in 0..n {
        let left = colors[(i + n - 1) % n];
        let right = colors[(i + 1) % n];
        if colors[i] != left && colors[i] != right {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3206;
    let mut circles: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10000 {
        let colors: Vec<i64> = (0..100).map(|_| next_random(&mut seed) % 2).collect();
        circles.push(colors);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..40 {
        for colors in circles.iter() {
            let count = number_of_alternating_groups(colors);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    println!("10000 circles of 100 tiles, 40 rounds: group sum {}, checksum {}", total, check);
}
