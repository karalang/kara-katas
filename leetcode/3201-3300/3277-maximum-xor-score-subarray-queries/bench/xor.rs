// LeetCode #3277 -- the bench, in Rust, the same as xor.kara:
// score[i][j] = score[i][j-1] ^ score[i+1][j], best[i][j] the largest of
// score[i][j], best[i][j-1] and best[i+1][j]; each query one lookup.

fn maximum_subarray_xor(nums: &Vec<i64>, queries: &Vec<Vec<i64>>) -> Vec<i64> {
    let n = nums.len();
    let mut score: Vec<Vec<i64>> = vec![vec![0; n]; n];
    let mut best: Vec<Vec<i64>> = vec![vec![0; n]; n];
    for i in (0..n).rev() {
        score[i][i] = nums[i];
        best[i][i] = nums[i];
        for j in i + 1..n {
            score[i][j] = score[i][j - 1] ^ score[i + 1][j];
            best[i][j] = score[i][j].max(best[i][j - 1].max(best[i + 1][j]));
        }
    }
    queries.iter().map(|q| best[q[0] as usize][q[1] as usize]).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 4 arrays of 2000 values below 2^31, the constraints' most, each
    // with 100000 random queries, all drawn before any is answered
    let mut seed = 3277;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    let mut asked: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..4 {
        arrays.push((0..2000).map(|_| next_random(&mut seed) * 65536 + next_random(&mut seed)).collect());
        asked.push(
            (0..100000)
                .map(|_| {
                    let a = next_random(&mut seed) % 2000;
                    let b = next_random(&mut seed) % 2000;
                    vec![a.min(b), a.max(b)]
                })
                .collect(),
        );
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for r in 0..4 {
        for &x in maximum_subarray_xor(&arrays[r], &asked[r]).iter() {
            total += x;
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("4 arrays of 2000 values, 100000 queries each: answer sum {}, checksum {}", total, check);
}
