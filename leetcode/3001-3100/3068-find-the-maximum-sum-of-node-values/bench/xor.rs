// LeetCode #3068 -- the bench twin of xor.kara in Rust.

fn maximum_value_sum(nums: &[i64], k: i64, _edges: &[[i64; 2]]) -> i64 {
    let mut sum = 0;
    let mut taken = 0;
    let mut least = i64::MAX;
    for &v in nums {
        let gain = (v ^ k) - v;
        sum += v;
        if gain > 0 {
            sum += gain;
            taken += 1;
        }
        least = least.min(gain.abs());
    }
    if taken % 2 == 0 {
        sum
    } else {
        sum - least
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (100i64, 20000i64, 10i64);
    let mut seed = 3068;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    let mut trees: Vec<Vec<[i64; 2]>> = Vec::new();
    for _ in 0..count {
        cases.push(
            (0..size)
                .map(|_| {
                    let hi = next_random(&mut seed);
                    (hi * 32768 + next_random(&mut seed)) % 1000000001
                })
                .collect(),
        );
        trees.push((1..size).map(|v| [next_random(&mut seed) % v, v]).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for c in 0..count {
            let best = maximum_value_sum(&cases[c as usize], 1 + (round * 99991 + c * 7919) % 1000000000, &trees[c as usize]);
            check = (check * 31 + best % 1000000007) % 1000000007;
        }
    }
    println!("{} trees of {} nodes, {} rounds: checksum {}", count, size, rounds, check);
}
