// LeetCode #3160 -- the ★ arm in Rust: two HashMaps, each ball's colour
// and each colour's count of balls, a colour dropped when its count
// reaches 0, the distinct colours the second map's length.
use std::collections::HashMap;

fn query_results(_limit: i64, queries: &[[i64; 2]]) -> Vec<i64> {
    let mut colour_of: HashMap<i64, i64> = HashMap::new();
    let mut balls_of: HashMap<i64, i64> = HashMap::new();
    let mut answer: Vec<i64> = Vec::new();
    for q in queries.iter() {
        let (ball, colour) = (q[0], q[1]);
        if let Some(&old) = colour_of.get(&ball) {
            let left = balls_of[&old] - 1;
            if left == 0 {
                balls_of.remove(&old);
            } else {
                balls_of.insert(old, left);
            }
        }
        colour_of.insert(ball, colour);
        let n = *balls_of.get(&colour).unwrap_or(&0);
        balls_of.insert(colour, n + 1);
        answer.push(balls_of.len() as i64);
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % top
}

fn queries_for(q: usize, balls: i64, colours: i64, seed: &mut i64) -> Vec<[i64; 2]> {
    (0..q)
        .map(|_| {
            let b = draw(balls, seed);
            let c = 1 + draw(colours, seed);
            [b, c]
        })
        .collect()
}

fn main() {
    let mut seed = 3160i64;
    let mut cases: Vec<(i64, Vec<[i64; 2]>)> = Vec::new();
    for &(balls, colours) in [(1000000001i64, 1000000000i64), (1000000001, 10), (10, 1000000000), (100, 100)].iter() {
        cases.push((balls - 1, queries_for(100000, balls, colours, &mut seed)));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..30 {
        for (limit, queries) in cases.iter() {
            for &a in query_results(*limit, queries).iter() {
                total += a;
                check = (check * 31 + a) % 1000000007;
            }
        }
    }
    println!("4 runs of 100000 queries, 30 rounds: {} in all, checksum {}", total, check);
}
