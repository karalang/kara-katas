// LeetCode #3028: Ant on the Boundary -- the bench twin of ant.kara:
// the ant's place kept as a running sum, and a return counted whenever
// a whole move ends on the boundary.
fn return_to_boundary_count(nums: &[i64]) -> i64 {
    let mut place = 0;
    let mut returns = 0;
    for &step in nums {
        place += step;
        if place == 0 {
            returns += 1;
        }
    }
    returns
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (100000, 100, 20i64);
    let mut seed = 3028;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..n).map(|_| {
            let step = 1 + next_random(&mut seed) % 3;
            if next_random(&mut seed) % 2 == 0 { step } else { -step }
        }).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + return_to_boundary_count(nums) + round) % 1000000007;
        }
    }
    println!("{} walks of {} steps, {} rounds: checksum {}", count, n, rounds, check);
}
