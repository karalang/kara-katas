// LeetCode #2459 bench -- Rust: the star arm (cycle
// decomposition against both sorted targets) on 2000
// random cases from the LCG: permutations of 0..n-1 with
// n in 1..1000, Fisher-Yates from the back.

fn target_cost(nums: &[i64], shift: i64, blank_target: i64) -> i64 {
    let n = nums.len() as i64;
    let mut visited = vec![false; nums.len()];
    let mut total = 0;
    for i in 0..n {
        if visited[i as usize] || (nums[i as usize] + shift) % n == i {
            visited[i as usize] = true;
            continue;
        }
        let mut length = 0;
        let mut contains_blank = false;
        let mut j = i;
        while !visited[j as usize] {
            visited[j as usize] = true;
            length += 1;
            if j == blank_target {
                contains_blank = true;
            }
            j = (nums[j as usize] + shift) % n;
        }
        total += if contains_blank { length - 1 } else { length + 1 };
    }
    total
}

fn sort_array(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    if n <= 1 {
        return 0;
    }
    let front = target_cost(nums, 0, 0);
    let back = target_cost(nums, n - 1, n - 1);
    if front < back { front } else { back }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2459;
    let mut check: i64 = 0;
    for _ in 0..2000 {
        let n = 1 + next_random(&mut seed) % 1000;
        let mut nums: Vec<i64> = (0..n).collect();
        let mut i = n - 1;
        while i > 0 {
            let j = next_random(&mut seed) % (i + 1);
            nums.swap(i as usize, j as usize);
            i -= 1;
        }
        let got = sort_array(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("2000 random cases: checksum {}", check);
}
