// LeetCode #3281 -- the bench, in Rust, the same as score.kara: binary
// search on the score, each gap checked by the greedy that puts each
// number as low as it may among the sorted starts.

fn fits(start: &Vec<i64>, d: i64, gap: i64) -> bool {
    let mut last = start[0];
    for i in 1..start.len() {
        let here = start[i].max(last + gap);
        if here > start[i] + d {
            return false;
        }
        last = here;
    }
    true
}

fn max_possible_score(start: &Vec<i64>, d: i64) -> i64 {
    let mut sorted = start.clone();
    sorted.sort();
    let n = sorted.len() as i64;
    let mut low = 0;
    let mut high = (sorted[(n - 1) as usize] + d - sorted[0]) / (n - 1);
    while low < high {
        let middle = (low + high + 1) / 2;
        if fits(&sorted, d, middle) {
            low = middle;
        } else {
            high = middle - 1;
        }
    }
    low
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 20 arrays of 100000 starts below 2^30, the constraints' most, each
    // with a d below 2^30, all drawn before any is answered
    let mut seed = 3281;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..20 {
        let start: Vec<i64> = (0..100000).map(|_| next_random(&mut seed) * 32768 + next_random(&mut seed)).collect();
        let d = next_random(&mut seed) * 32768 + next_random(&mut seed);
        cases.push((start, d));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (start, d) in &cases {
        let score = max_possible_score(start, *d);
        total += score;
        check = (check * 31 + score) % 1000000007;
    }
    println!("20 arrays of 100000 starts: score sum {}, checksum {}", total, check);
}
