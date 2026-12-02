// LeetCode #1928: Minimum Cost to Reach Destination in Time -- bench: the ★
// arm over 20 maps of 1000 cities and 1000 roads built once, 100 calls

fn min_cost(max_time: i64, edges: &[Vec<i64>], passing_fees: &[i64]) -> i64 {
    let n = passing_fees.len();
    let none = i64::MAX;
    let mut cost = vec![vec![none; n]; (max_time + 1) as usize];
    cost[0][0] = passing_fees[0];
    for t in 1..=max_time as usize {
        for e in edges.iter() {
            let (x, y, time) = (e[0] as usize, e[1] as usize, e[2] as usize);
            if time <= t {
                if cost[t - time][x] != none {
                    cost[t][y] = cost[t][y].min(cost[t - time][x] + passing_fees[y]);
                }
                if cost[t - time][y] != none {
                    cost[t][x] = cost[t][x].min(cost[t - time][y] + passing_fees[x]);
                }
            }
        }
    }
    let best = (0..=max_time as usize).map(|t| cost[t][n - 1]).min().unwrap();
    if best == none { -1 } else { best }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn map_of(seed: &mut i64) -> Vec<Vec<i64>> {
    let mut list = Vec::new();
    for v in 1..1000 {
        let u = next_random(seed) % v;
        list.push(vec![v, u, 1 + next_random(seed) % 10]);
    }
    let x = next_random(seed) % 1000;
    let y = (x + 1 + next_random(seed) % 999) % 1000;
    list.push(vec![x, y, 1 + next_random(seed) % 10]);
    list
}

fn main() {
    let mut seed = 1928;
    let mut maps = Vec::new();
    let mut fees: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        maps.push(map_of(&mut seed));
        fees.push((0..1000).map(|_| 1 + next_random(&mut seed) % 1000).collect());
    }
    let mut check: i64 = 0;
    for i in 0..100i64 {
        let k = ((check + i) % 20) as usize;
        let max_time = 500 + (check + 7 * i) % 501;
        let got = min_cost(max_time, &maps[k], &fees[k]);
        check = (check * 31 + got + 2) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
