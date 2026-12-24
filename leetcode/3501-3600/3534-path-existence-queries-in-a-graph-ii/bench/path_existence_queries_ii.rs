// LeetCode #3534 bench -- Rust: the
// star arm (sort by value, farthest-
// reach binary lifting) on 10 rounds of
// n = 50000 nodes whose values are the
// even numbers 0..99998 in permuted
// order -- nums[i] = ((start + i *
// 49999) % 50000) * 2, with start drawn
// per round from the LCG (seed 3534);
// 49999 is coprime to 50000, so the
// values are a permutation. With
// max_diff = 7 one edge advances at
// most 3 sorted positions, so distant
// queries need up to ~16666 edges and
// the lifting table does real work.
// Each round then draws 50000 query
// endpoint pairs from the same LCG.
// Generation is inside the timed
// region. The checksum folds in every
// answer.

fn path_existence_queries_ii(
    n: i64,
    nums: &[i64],
    max_diff: i64,
    queries: &[Vec<i64>],
) -> Vec<i64> {
    let mut pairs: Vec<(i64, i64)> = Vec::new();
    for i in 0..n {
        pairs.push((nums[i as usize], i));
    }
    pairs.sort();
    let mut vals: Vec<i64> = Vec::new();
    let mut pos: Vec<i64> = vec![0; n as usize];
    for p in 0..n {
        vals.push(pairs[p as usize].0);
        pos[pairs[p as usize].1 as usize] = p;
    }
    let mut comp: Vec<i64> = Vec::new();
    let mut reach: Vec<i64> = Vec::new();
    let mut r: i64 = 0;
    for p in 0..n {
        if p == 0 {
            comp.push(0);
        } else if vals[p as usize]
            - vals[(p - 1) as usize]
            > max_diff
        {
            comp.push(comp[(p - 1) as usize] + 1);
        } else {
            comp.push(comp[(p - 1) as usize]);
        }
        if r < p {
            r = p;
        }
        while r + 1 < n
            && vals[(r + 1) as usize]
                - vals[p as usize]
                <= max_diff
        {
            r += 1;
        }
        reach.push(r);
    }
    let mut levels: i64 = 1;
    let mut power: i64 = 2;
    while power <= n {
        levels += 1;
        power *= 2;
    }
    let mut pow2: Vec<i64> = vec![1];
    for _k in 1..levels {
        pow2.push(pow2[pow2.len() - 1] * 2);
    }
    let mut up: Vec<Vec<i64>> = vec![reach];
    for k in 1..levels {
        let mut row: Vec<i64> = Vec::new();
        for p in 0..n {
            let mid =
                up[(k - 1) as usize][p as usize];
            row.push(
                up[(k - 1) as usize][mid as usize],
            );
        }
        up.push(row);
    }
    let mut answers: Vec<i64> = Vec::new();
    for q in queries {
        let mut lo = pos[q[0] as usize];
        let mut hi = pos[q[1] as usize];
        if lo > hi {
            std::mem::swap(&mut lo, &mut hi);
        }
        if lo == hi {
            answers.push(0);
        } else if comp[lo as usize]
            != comp[hi as usize]
        {
            answers.push(-1);
        } else {
            let mut cur = lo;
            let mut steps: i64 = 0;
            for kk in 0..levels {
                let k = levels - 1 - kk;
                if up[k as usize][cur as usize]
                    < hi
                {
                    cur =
                        up[k as usize][cur as usize];
                    steps += pow2[k as usize];
                }
            }
            answers.push(steps + 1);
        }
    }
    answers
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold_answer(check: i64, answer: i64) -> i64 {
    (check * 131 + answer + 2) % 1000000007
}

fn main() {
    let mut seed: i64 = 3534;
    let mut check: i64 = 0;
    for _round in 0..10 {
        let start = next_random(&mut seed) % 50000;
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..50000i64 {
            nums.push(
                ((start + i * 49999) % 50000) * 2,
            );
        }
        let mut queries: Vec<Vec<i64>> = Vec::new();
        for _i in 0..50000 {
            queries.push(vec![
                next_random(&mut seed) % 50000,
                next_random(&mut seed) % 50000,
            ]);
        }
        let answers = path_existence_queries_ii(
            50000, &nums, 7, &queries,
        );
        for answer in &answers {
            check = fold_answer(check, *answer);
        }
    }
    println!("10 rounds: checksum {}", check);
}
