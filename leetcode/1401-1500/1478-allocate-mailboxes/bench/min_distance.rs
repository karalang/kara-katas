// LeetCode #1478: Allocate Mailboxes -- bench, Rust mirror of
// min_distance.kara

fn min_distance(houses: &[i32], k: i32) -> i32 {
    let mut h = houses.to_vec();
    h.sort();
    let n = h.len();
    let mut cost = vec![vec![0i32; n]; n];
    for len in 2..=n {
        for i in 0..=n - len {
            let j = i + len - 1;
            let inner = if len > 2 { cost[i + 1][j - 1] } else { 0 };
            cost[i][j] = inner + h[j] - h[i];
        }
    }
    let far = i32::MAX;
    let mut best = vec![far; n + 1];
    best[0] = 0;
    for _ in 0..k {
        let mut next = vec![far; n + 1];
        next[0] = 0;
        for j in 1..=n {
            for i in 0..j {
                if best[i] < far {
                    next[j] = next[j].min(best[i] + cost[i][j - 1]);
                }
            }
        }
        best = next;
    }
    best[n]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1478;
    let mut taken = vec![false; 10001];
    let mut houses: Vec<i32> = Vec::new();
    while houses.len() < 100 {
        let p = (1 + next_random(&mut seed) % 10000) as usize;
        if !taken[p] {
            taken[p] = true;
            houses.push(p as i32);
        }
    }
    let mut check: i64 = 0;
    for pass in 0..500i64 {
        let p = (1 + check % 10000) as usize;
        if !taken[p] {
            let i = (check % 100) as usize;
            taken[houses[i] as usize] = false;
            taken[p] = true;
            houses[i] = p as i32;
        }
        let k = (1 + (check / 100) % 100) as i32;
        check = (check * 31 + min_distance(&houses, k) as i64 + pass) % 1000000007;
    }
    println!("500 passes over 100 houses: checksum {}", check);
}
