// LeetCode #3025: Find the Number of Ways to Place People I -- the
// bench twin of place.kara: the points sorted by x rising and y
// falling, and walking on from each A, a point no higher than A counted
// when it stands above every such point already passed.
fn number_of_pairs(points: &[Vec<i64>]) -> i64 {
    let mut sorted = points.to_vec();
    sorted.sort_by(|a, b| a[0].cmp(&b[0]).then(b[1].cmp(&a[1])));
    let n = sorted.len();
    let mut pairs = 0;
    for i in 0..n {
        let top = sorted[i][1];
        let mut highest = -1;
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
    let (count, n, rounds) = (20000, 50, 5i64);
    let mut seed = 3025;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..count {
        let mut seen = vec![false; 51 * 51];
        let mut points: Vec<Vec<i64>> = Vec::new();
        while points.len() < n {
            let x = next_random(&mut seed) % 51;
            let y = next_random(&mut seed) % 51;
            if !seen[(x * 51 + y) as usize] {
                seen[(x * 51 + y) as usize] = true;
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
