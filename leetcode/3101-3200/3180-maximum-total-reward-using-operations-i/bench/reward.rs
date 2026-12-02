// Mirror of reward.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn max_total_reward(mut values: Vec<i64>) -> i64 {
    values.sort();
    let largest = values[values.len() - 1] as usize;
    let mut reachable: Vec<bool> = vec![false; 2 * largest];
    reachable[0] = true;
    for &v in values.iter() {
        let v = v as usize;
        for total in (0..v).rev() {
            if reachable[total] {
                reachable[total + v] = true;
            }
        }
    }
    (0..2 * largest).rev().find(|&t| reachable[t]).unwrap() as i64
}

fn main() {
    let mut seed: i64 = 3180;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..64 {
        arrays.push((0..2000).map(|_| 1 + next_random(&mut seed) % 2000).collect());
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for values in arrays.iter() {
        let reward = max_total_reward(values.clone());
        total += reward;
        check = (check * 31 + reward) % 1000000007;
    }
    println!("64 arrays of 2000 values: reward sum {}, checksum {}", total, check);
}
