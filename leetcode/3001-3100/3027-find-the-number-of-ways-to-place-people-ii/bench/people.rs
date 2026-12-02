// LeetCode #3027: Find the Number of Ways to Place People II -- the
// bench twin of people.kara: the points sorted by x rising and y
// falling, and walking on from each A, a point no higher than A counted
// when it stands above every such point already passed.
use std::collections::HashSet;

fn number_of_pairs(points: &[Vec<i64>]) -> i64 {
    let mut sorted = points.to_vec();
    sorted.sort_by(|a, b| a[0].cmp(&b[0]).then(b[1].cmp(&a[1])));
    let n = sorted.len();
    let mut pairs = 0;
    for i in 0..n {
        let top = sorted[i][1];
        let mut highest = i64::MIN;
        for j in i + 1..n {
            let y = sorted[j][1];
            if y <= top && y > highest {
                pairs += 1;
                highest = y;
            }
        }
    }
    pairs
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (20, 1000, 5i64);
    let mut seed = 3027;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let mut seen: HashSet<(i64, i64)> = HashSet::new();
        let mut points: Vec<Vec<i64>> = Vec::new();
        while points.len() < n {
            let (hi, lo) = (next_random(&mut seed), next_random(&mut seed));
            let x = (hi << 15 | lo) % 2000000001 - 1000000000;
            let (hi, lo) = (next_random(&mut seed), next_random(&mut seed));
            let y = (hi << 15 | lo) % 2000000001 - 1000000000;
            if seen.insert((x, y)) {
                points.push(vec![x, y]);
            }
        }
        cases.push(points);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for points in cases.iter() {
            check = (check * 31 + number_of_pairs(points) + round) % 1000000007;
        }
    }
    println!("{} sets of {} points, {} rounds: checksum {}", count, n, rounds, check);
}
