// LeetCode #1475: Final Prices With a Special Discount in a Shop -- bench,
// Rust mirror of final_prices.kara

fn final_prices(prices: &[i32]) -> Vec<i32> {
    let mut paid = prices.to_vec();
    let mut waiting: Vec<usize> = Vec::new();
    for (j, &p) in prices.iter().enumerate() {
        while let Some(&i) = waiting.last() {
            if prices[i] < p {
                break;
            }
            paid[i] -= p;
            waiting.pop();
        }
        waiting.push(j);
    }
    paid
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1475;
    let mut shops: Vec<Vec<i32>> = Vec::new();
    for _ in 0..1000 {
        shops.push((0..500).map(|_| (1 + next_random(&mut seed) % 1000) as i32).collect());
    }
    let mut check: i64 = 0;
    for pass in 0..40 {
        for s in 0..1000 {
            shops[s][(check % 500) as usize] = (1 + (check / 7) % 1000) as i32;
            let paid = final_prices(&shops[s]);
            let mut sum: i64 = 0;
            for (j, &x) in paid.iter().enumerate() {
                sum += x as i64 * (j as i64 + 1);
            }
            check = (check * 31 + sum + pass) % 1000000007;
        }
    }
    println!("40 passes over 1000 shops of 500 prices: checksum {check}");
}
