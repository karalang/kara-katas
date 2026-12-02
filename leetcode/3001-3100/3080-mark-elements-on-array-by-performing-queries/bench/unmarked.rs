// LeetCode #3080 bench -- the ★ arm: the places sorted by (value,
// place), and a cursor through that order skipping places marked.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn unmarked_sum_array(nums: &[i64], queries: &[[i64; 2]]) -> Vec<i64> {
    let n = nums.len();
    let mut order: Vec<usize> = (0..n).collect();
    order.sort_by_key(|&i| (nums[i], i));
    let mut marked = vec![false; n];
    let mut left: i64 = nums.iter().sum();
    let mut cursor = 0;
    let mut answer: Vec<i64> = Vec::new();
    for q in queries.iter() {
        let (index, k) = (q[0] as usize, q[1]);
        if !marked[index] {
            marked[index] = true;
            left -= nums[index];
        }
        let mut more = k;
        while more > 0 && cursor < n {
            let i = order[cursor];
            cursor += 1;
            if !marked[i] {
                marked[i] = true;
                left -= nums[i];
                more -= 1;
            }
        }
        answer.push(left);
    }
    answer
}

fn main() {
    let (count, size, rounds) = (10, 100000i64, 2);
    let mut seed = 3080;
    let mut cases: Vec<(Vec<i64>, Vec<[i64; 2]>)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..size).map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 100000).collect();
        let queries: Vec<[i64; 2]> = (0..size)
            .map(|_| [(next_random(&mut seed) * 32768 + next_random(&mut seed)) % size, next_random(&mut seed) % 3])
            .collect();
        cases.push((nums, queries));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (nums, queries) in cases.iter() {
            for a in unmarked_sum_array(nums, queries).iter() {
                check = (check * 31 + *a + round) % 1000000007;
            }
        }
    }
    println!("{} cases of {} values and queries, {} rounds: checksum {}", count, size, rounds, check);
}
