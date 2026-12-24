// LeetCode #1989 bench -- Rust: the star arm (two-pointer greedy
// over the catcher and target index queues) on 100 rounds of 50000-element random teams from the LCG (each person 0 or 1, dist 1 to 4 drawn first each round).
fn max_people_caught_tag(team: &[i64], dist: i64) -> i64 {
    let mut catchers: Vec<i64> = Vec::new();
    let mut targets: Vec<i64> = Vec::new();
    for i in 0..team.len() {
        if team[i] == 1 {
            catchers.push(i as i64);
        } else {
            targets.push(i as i64);
        }
    }
    let mut i: usize = 0;
    let mut j: usize = 0;
    let mut caught: i64 = 0;
    while i < catchers.len() && j < targets.len() {
        if targets[j] < catchers[i] - dist {
            j += 1;
        } else if targets[j] <= catchers[i] + dist {
            caught += 1;
            i += 1;
            j += 1;
        } else {
            i += 1;
        }
    }
    caught
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn bench_case(seed: &mut i64, n: i64) -> (Vec<i64>, i64) {
    let dist = 1 + next_random(seed) % 4;
    let mut team: Vec<i64> = vec![0; n as usize];
    for i in 0..n {
        team[i as usize] = next_random(seed) % 2;
    }
    (team, dist)
}

fn main() {
    let mut seed: i64 = 1989;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let (team, dist) = bench_case(&mut seed, 50000);
        let got = max_people_caught_tag(&team, dist);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 rounds of 50000 random teams: checksum {}", check);
}
