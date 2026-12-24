// LeetCode #3535 bench -- Rust: the star
// arm (root potentials plus a modular-
// inverse ratio per query) on 10 trees
// of 50000 units with 50000 queries
// each. Each tree is a random recursive
// tree from the LCG (seed 3535): unit i
// picks a parent below i and a factor
// in 1..=10^9 from two draws, then the
// edges are shuffled, then each query
// end is drawn from two LCG draws
// combined modulo 50000. Generation is
// inside the timed region. The checksum
// folds in every query answer, then the
// answer length, per tree.

fn pow_mod(base: i64, exp: i64) -> i64 {
    let mut result: i64 = 1;
    let mut b = base % 1000000007;
    let mut e = exp;
    while e > 0 {
        if e % 2 == 1 {
            result = result * b % 1000000007;
        }
        b = b * b % 1000000007;
        e /= 2;
    }
    result
}

fn query_conversions(
    conversions: &[Vec<i64>],
    queries: &[Vec<i64>],
) -> Vec<i64> {
    let n = conversions.len() + 1;
    let mut children: Vec<Vec<(i64, i64)>> =
        vec![Vec::new(); n];
    for edge in conversions {
        children[edge[0] as usize]
            .push((edge[1], edge[2]));
    }
    let mut pot = vec![0i64; n];
    let mut seen = vec![false; n];
    pot[0] = 1;
    seen[0] = true;
    let mut stack: Vec<i64> = vec![0];
    while let Some(unit) = stack.pop() {
        for &(target, factor) in
            &children[unit as usize]
        {
            if !seen[target as usize] {
                seen[target as usize] = true;
                pot[target as usize] =
                    pot[unit as usize] * factor
                        % 1000000007;
                stack.push(target);
            }
        }
    }
    queries
        .iter()
        .map(|query| {
            pot[query[1] as usize]
                * pow_mod(
                    pot[query[0] as usize],
                    1000000005,
                )
                % 1000000007
        })
        .collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn shuffle_edges(
    conversions: &mut Vec<Vec<i64>>,
    seed: &mut i64,
) {
    let mut i = conversions.len() as i64 - 1;
    while i > 0 {
        let j = next_random(seed) % (i + 1);
        conversions.swap(i as usize, j as usize);
        i -= 1;
    }
}

fn fold_answer(check: i64, answer: &[i64]) -> i64 {
    let mut folded = check;
    for value in answer {
        folded =
            (folded * 131 + *value) % 1000000007;
    }
    (folded * 131 + answer.len() as i64) % 1000000007
}

fn main() {
    let mut seed: i64 = 3535;
    let mut check: i64 = 0;
    for _tree in 0..10 {
        let mut conversions: Vec<Vec<i64>> =
            Vec::new();
        for unit in 1..50000i64 {
            let parent = next_random(&mut seed) % unit;
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            let factor =
                1 + (hi * 32768 + lo) % 1000000000;
            conversions.push(vec![parent, unit, factor]);
        }
        shuffle_edges(&mut conversions, &mut seed);
        let mut queries: Vec<Vec<i64>> = Vec::new();
        for _query in 0..50000 {
            let hi_a = next_random(&mut seed);
            let lo_a = next_random(&mut seed);
            let a = (hi_a * 32768 + lo_a) % 50000;
            let hi_b = next_random(&mut seed);
            let lo_b = next_random(&mut seed);
            let b = (hi_b * 32768 + lo_b) % 50000;
            queries.push(vec![a, b]);
        }
        check = fold_answer(
            check,
            &query_conversions(&conversions, &queries),
        );
    }
    println!("10 trees: checksum {}", check);
}
