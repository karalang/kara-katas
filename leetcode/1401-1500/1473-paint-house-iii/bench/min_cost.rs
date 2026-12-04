// LeetCode #1473: Paint House III -- bench, Rust mirror of min_cost.kara

fn min_cost(houses: &[i32], cost: &[Vec<i32>], m: i32, n: i32, target: i32) -> i32 {
    let never = 1000000000;
    let (n, t) = (n as usize, target as usize);
    let mut best = vec![vec![never; n + 1]; t + 1];
    for c in 1..=n {
        if houses[0] == 0 {
            best[1][c] = cost[0][c - 1];
        } else if houses[0] as usize == c {
            best[1][c] = 0;
        }
    }
    for i in 1..m as usize {
        let mut next = vec![vec![never; n + 1]; t + 1];
        for k in 1..=t {
            for c in 1..=n {
                if houses[i] != 0 && houses[i] as usize != c {
                    continue;
                }
                let mut least = best[k][c];
                for p in 1..=n {
                    if p != c {
                        least = least.min(best[k - 1][p]);
                    }
                }
                if least < never {
                    next[k][c] = least + if houses[i] == 0 { cost[i][c - 1] } else { 0 };
                }
            }
        }
        best = next;
    }
    let mut answer = never;
    for c in 1..=n {
        answer = answer.min(best[t][c]);
    }
    if answer == never { -1 } else { answer }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1473;
    let mut houses: Vec<i32> = Vec::new();
    let mut cost: Vec<Vec<i32>> = Vec::new();
    for _ in 0..100 {
        let color = if next_random(&mut seed) % 10 == 0 { 1 + next_random(&mut seed) % 20 } else { 0 };
        houses.push(color as i32);
        cost.push((0..20).map(|_| (1 + next_random(&mut seed) % 10000) as i32).collect());
    }
    let mut check: i64 = 0;
    for pass in 0..400 {
        cost[(check % 100) as usize][((check / 100) % 20) as usize] = (1 + (check / 7) % 10000) as i32;
        let target = (10 + (check + pass) % 30) as i32;
        let got = min_cost(&houses, &cost, 100, 20, target);
        check = (check * 31 + got as i64 + 2) % 1000000007;
    }
    println!("400 passes over 100 houses and 20 colors: checksum {check}");
}
