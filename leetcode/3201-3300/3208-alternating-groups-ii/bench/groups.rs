// Mirror of groups.kara (the ★ arm) and its bench.

fn number_of_alternating_groups(colors: &[i64], k: i64) -> i64 {
    let n = colors.len() as i64;
    let mut run = 1;
    let mut count = 0;
    for i in 1..n + k - 1 {
        if colors[(i % n) as usize] != colors[((i - 1) % n) as usize] {
            run += 1;
        } else {
            run = 1;
        }
        if i >= k - 1 && run >= k {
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
    let mut seed = 3208;
    let ks = [3, 5, 10, 50, 100, 500, 1000, 5000, 50000, 100000];
    let mut circles: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut colors: Vec<i64> = vec![next_random(&mut seed) % 2];
        for i in 1..100000 {
            let last = colors[i - 1];
            colors.push(if next_random(&mut seed) % 20 == 0 { last } else { 1 - last });
        }
        circles.push(colors);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..30 {
        for (t, colors) in circles.iter().enumerate() {
            let count = number_of_alternating_groups(colors, ks[t]);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    println!("10 circles of 100000 tiles, 30 rounds: group sum {}, checksum {}", total, check);
}
