// LeetCode #3532 bench -- Rust: the
// star arm (component labels from one
// scan) on 100 instances of n = 50000
// with 50000 queries each. nums[i] =
// i + 4 * (i / 100) + start, so gaps
// are 1 inside each block of 100 nodes
// and 5 across a block boundary; with
// max_diff = 1 the components are
// exactly those blocks. start is drawn
// per instance from the LCG (seed
// 3532, taken mod 1000). Queries take
// u = (start + i * 99991) % 50000 (a
// coprime step, so u permutes the
// nodes) and v = u + offset with
// offset = (i * 37 + start) % 201 - 100,
// clamped to 0..49999, so about half
// the queries stay inside one block.
// Generation is inside the timed
// region. The checksum folds in each
// instance's true count.

fn path_existence_queries_i(
    n: i64,
    nums: &[i64],
    max_diff: i64,
    queries: &[Vec<i64>],
) -> Vec<bool> {
    let mut label: Vec<i64> = Vec::new();
    let mut current: i64 = 0;
    for i in 0..n as usize {
        if i > 0 && nums[i] - nums[i - 1] > max_diff {
            current += 1;
        }
        label.push(current);
    }
    let mut answer: Vec<bool> = Vec::new();
    for q in queries {
        answer.push(
            label[q[0] as usize] == label[q[1] as usize],
        );
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold_answer(check: i64, answer: i64) -> i64 {
    (check * 131 + answer + 1) % 1000000007
}

fn main() {
    let mut seed: i64 = 3532;
    let mut check: i64 = 0;
    for _instance in 0..100 {
        let start = next_random(&mut seed) % 1000;
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..50000i64 {
            nums.push(i + 4 * (i / 100) + start);
        }
        let mut queries: Vec<Vec<i64>> = Vec::new();
        for i in 0..50000i64 {
            let u = (start + i * 99991) % 50000;
            let offset = (i * 37 + start) % 201 - 100;
            let mut v = u + offset;
            if v < 0 {
                v = 0;
            }
            if v > 49999 {
                v = 49999;
            }
            queries.push(vec![u, v]);
        }
        let answer =
            path_existence_queries_i(50000, &nums, 1, &queries);
        let mut true_count: i64 = 0;
        for b in &answer {
            if *b {
                true_count += 1;
            }
        }
        check = fold_answer(check, true_count);
    }
    println!("100 instances: checksum {}", check);
}
