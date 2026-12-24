// LeetCode #3528 bench -- Rust: the star
// arm (adjacency lists plus an iterative
// DFS from unit 0) on 20 trees of 50000
// units. Each tree is a random recursive
// tree from the LCG (seed 3528): unit i
// picks a parent below i and a factor in
// 1..=10^9 from two draws, then the edges
// are shuffled. Generation is inside the
// timed region. The checksum folds in
// every unit's answer, then the answer
// length, per tree.

fn base_unit_conversions(
    conversions: &[Vec<i64>],
) -> Vec<i64> {
    let n = conversions.len() + 1;
    let mut children: Vec<Vec<(i64, i64)>> =
        vec![Vec::new(); n];
    for edge in conversions {
        children[edge[0] as usize]
            .push((edge[1], edge[2]));
    }
    let mut ans = vec![0i64; n];
    let mut seen = vec![false; n];
    ans[0] = 1;
    seen[0] = true;
    let mut stack: Vec<i64> = vec![0];
    while let Some(unit) = stack.pop() {
        for &(target, factor) in
            &children[unit as usize]
        {
            if !seen[target as usize] {
                seen[target as usize] = true;
                ans[target as usize] =
                    ans[unit as usize] * factor
                        % 1000000007;
                stack.push(target);
            }
        }
    }
    ans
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
    let mut seed: i64 = 3528;
    let mut check: i64 = 0;
    for _tree in 0..20 {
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
        check = fold_answer(
            check,
            &base_unit_conversions(&conversions),
        );
    }
    println!("20 trees: checksum {}", check);
}
