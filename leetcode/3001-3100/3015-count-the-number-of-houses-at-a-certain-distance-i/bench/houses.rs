// LeetCode #3015: Count the Number of Houses at a Certain Distance I --
// the bench twin of houses.kara: every pair i < j, the shortest way
// along the street or across the extra street either way, counted twice.
fn count_of_pairs(n: i64, x: i64, y: i64) -> Vec<i64> {
    let mut result = vec![0i64; n as usize];
    for i in 1..n + 1 {
        for j in i + 1..n + 1 {
            let along = j - i;
            let across = (x - i).abs() + 1 + (y - j).abs();
            let back = (y - i).abs() + 1 + (x - j).abs();
            let d = along.min(across).min(back);
            result[(d - 1) as usize] += 2;
        }
    }
    result
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (2000, 100i64, 5i64);
    let mut seed = 3015;
    let mut streets: Vec<(i64, i64)> = Vec::new();
    for _ in 0..count {
        let x = 1 + next_random(&mut seed) % n;
        let y = 1 + next_random(&mut seed) % n;
        streets.push((x, y));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for &(x, y) in streets.iter() {
            for c in count_of_pairs(n, x, y).iter() {
                check = (check * 31 + c + round) % 1000000007;
            }
        }
    }
    println!("{} streets of {} houses, {} rounds: checksum {}", count, n, rounds, check);
}
