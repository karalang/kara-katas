// LeetCode #3024: Type of Triangle -- the bench twin of triangle.kara:
// the sides sorted, no triangle when the two shorter ones reach no
// further than the longest, then the kind read off the sorted sides.
fn triangle_type(nums: &[i64]) -> String {
    let mut sides = nums.to_vec();
    sides.sort();
    if sides[0] + sides[1] <= sides[2] {
        return "none".to_string();
    }
    if sides[0] == sides[2] {
        "equilateral".to_string()
    } else if sides[0] == sides[1] || sides[1] == sides[2] {
        "isosceles".to_string()
    } else {
        "scalene".to_string()
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (200000, 10i64);
    let mut seed = 3024;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let top = [3, 10, 100][(next_random(&mut seed) % 3) as usize];
        cases.push((0..3).map(|_| 1 + next_random(&mut seed) % top).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + triangle_type(nums).len() as i64 + round) % 1000000007;
        }
    }
    println!("{} triples, {} rounds: checksum {}", count, rounds, check);
}
