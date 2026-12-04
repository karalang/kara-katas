// LeetCode #1386 bench -- Rust: the ★ arm: the taken seats of each row
// that has any kept as a bit mask in a `HashMap`; such a row holds two
// groups when seats 2 to 9 are free, else one when the left, middle or
// right block is; every other row holds two.

use std::collections::HashMap;

fn max_number_of_families(n: i32, reserved_seats: &[[i32; 2]]) -> i32 {
    let mut taken: HashMap<i32, i32> = HashMap::new();
    for seat in reserved_seats {
        let mask = *taken.get(&seat[0]).unwrap_or(&0);
        taken.insert(seat[0], mask | (1 << seat[1]));
    }
    let left = 0b0000111100;
    let middle = 0b0011110000;
    let right = 0b1111000000;
    let mut groups = 2 * (n - taken.len() as i32);
    for (_, &mask) in &taken {
        if mask & (left | right) == 0 {
            groups += 2;
        } else if mask & left == 0 || mask & middle == 0 || mask & right == 0 {
            groups += 1;
        }
    }
    groups
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let rows: i64 = 4000;
    let mut seed: i64 = 1386;
    let mut taken = vec![false; (10 * rows) as usize];
    let mut reserved: Vec<[i32; 2]> = Vec::new();
    while reserved.len() < 10000 {
        let at = next_random(&mut seed) % (10 * rows);
        if !taken[at as usize] {
            taken[at as usize] = true;
            reserved.push([(at / 10 + 1) as i32, (at % 10 + 1) as i32]);
        }
    }
    let mut check: i64 = 0;
    for _ in 0..1000 {
        seed = (seed + check) % 2147483648;
        let i = (next_random(&mut seed) % 10000) as usize;
        let at = next_random(&mut seed) % (10 * rows);
        if !taken[at as usize] {
            taken[((reserved[i][0] - 1) * 10 + reserved[i][1] - 1) as usize] = false;
            taken[at as usize] = true;
            reserved[i] = [(at / 10 + 1) as i32, (at % 10 + 1) as i32];
        }
        check = (check * 131 + max_number_of_families(1000000000, &reserved) as i64) % 1000000007;
    }
    println!("1000 rounds over 10^4 seats in 10^9 rows: checksum {}", check);
}
