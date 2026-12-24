// LeetCode #3457 bench -- Rust: the star arm (sort once,
// odd days gain the heaviest (d + 1) / 2 pizzas, even days
// gain every second pizza below the spent one) on 100
// random arrays from the LCG: 200000 pizzas each (the
// constraint maximum), weights in 1..100000. The checksum
// folds in each answer.

fn max_weight(pizzas: &[i64]) -> i64 {
    let mut p = pizzas.to_vec();
    p.sort_unstable();
    let days = p.len() / 4;
    let odd = (days + 1) / 2;
    let even = days / 2;
    let odd_sum: i64 = p.iter().rev().take(odd).sum();
    let even_sum: i64 = p.iter().rev().skip(odd + 1).step_by(2).take(even).sum();
    odd_sum + even_sum
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3457;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let pizzas: Vec<i64> = (0..200000)
            .map(|_| 1 + next_random(&mut seed) % 100000)
            .collect();
        check = (check * 131 + max_weight(&pizzas)) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
