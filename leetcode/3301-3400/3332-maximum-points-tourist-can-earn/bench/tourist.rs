// LeetCode #3332 -- the bench in Rust, the ★ arm: a table by city of the
// most points with the tourist there at the start of a day, rolled
// forward one day at a time: from each city, staying earns that day's
// stay score, and moving earns the travel score to where it goes.

fn max_score(n: usize, k: usize, stay_score: &Vec<Vec<i64>>, travel_score: &Vec<Vec<i64>>) -> i64 {
    let mut best: Vec<i64> = vec![0; n];
    for day in 0..k {
        let mut next: Vec<i64> = vec![0; n];
        for from in 0..n {
            for to in 0..n {
                let earned = if to == from { stay_score[day][from] } else { travel_score[from][to] };
                next[to] = next[to].max(best[from] + earned);
            }
        }
        best = next;
    }
    best.iter().copied().max().unwrap_or(0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_scores(seed: &mut i64, n: usize, k: usize, top: i64) -> (Vec<Vec<i64>>, Vec<Vec<i64>>) {
    let stay: Vec<Vec<i64>> = (0..k).map(|_| (0..n).map(|_| 1 + next_random(seed) % top).collect()).collect();
    let travel: Vec<Vec<i64>> = (0..n).map(|i| (0..n).map(|j| if i == j { 0 } else { 1 + next_random(seed) % top }).collect()).collect();
    (stay, travel)
}

fn main() {
    // 10 tours of 200 cities and 200 days, the constraints' most, scores
    // from 1 to a top of 1 to 100, all drawn before any is answered
    let mut seed: i64 = 3332;
    let mut cases: Vec<(Vec<Vec<i64>>, Vec<Vec<i64>>)> = Vec::new();
    for _ in 0..10 {
        let top = 1 + next_random(&mut seed) % 100;
        cases.push(random_scores(&mut seed, 200, 200, top));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (stay, travel) in &cases {
        let score = max_score(200, 200, stay, travel);
        total += score;
        check = (check * 31 + score) % 1000000007;
    }
    println!("{} tours of 200 cities and 200 days: sum {}, checksum {}", cases.len(), total, check);
}
