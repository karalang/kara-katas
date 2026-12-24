// LeetCode #3514 bench -- Rust: the star
// arm (distinct values from a boolean
// present table, a boolean pair-XOR table,
// then the marked pairs walked against
// every distinct value, counting new
// triple XORs with an early stop at 2048)
// on 50 random cases of 1500 values in
// 1..=1500 from the LCG (seed 3514). Each
// case has roughly 940 distinct values, so
// the pair stage runs about 440000
// iterations and the triple XORs saturate
// all 2048 values. Generation is inside
// the timed region. The checksum folds in
// each answer.

fn unique_xor_triplets(nums: &[i64]) -> i64 {
    let mut present = vec![false; 2048];
    for &x in nums {
        present[x as usize] = true;
    }
    let distinct: Vec<i64> = (0..2048)
        .filter(|&v| present[v as usize])
        .collect();
    if distinct.is_empty() {
        return 0;
    }
    let mut pair = vec![false; 2048];
    for i in 0..distinct.len() {
        for j in i..distinct.len() {
            pair[(distinct[i] ^ distinct[j]) as usize] = true;
        }
    }
    let mut triple = vec![false; 2048];
    let mut count: i64 = 0;
    for p in 0..2048i64 {
        if pair[p as usize] {
            for &c in &distinct {
                let t = (p ^ c) as usize;
                if !triple[t] {
                    triple[t] = true;
                    count += 1;
                }
            }
            if count == 2048 {
                break;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3514;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let nums: Vec<i64> = (0..1500)
            .map(|_| 1 + next_random(&mut seed) % 1500)
            .collect();
        let got = unique_xor_triplets(&nums);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
