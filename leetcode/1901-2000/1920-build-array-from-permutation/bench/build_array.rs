// LeetCode #1920: Build Array from Permutation -- bench: the ★ arm over 20
// permutations of 1000 places built once, 500000 calls

fn build_array(nums: &[i64]) -> Vec<i64> {
    nums.iter().map(|&x| nums[x as usize]).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn permutation(seed: &mut i64, n: i64) -> Vec<i64> {
    let mut p: Vec<i64> = (0..n).collect();
    for i in (1..n).rev() {
        let j = next_random(seed) % (i + 1);
        p.swap(i as usize, j as usize);
    }
    p
}

fn main() {
    let mut seed = 1920;
    let mut perms: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        perms.push(permutation(&mut seed, 1000));
    }
    let mut check: i64 = 0;
    for i in 0..500000i64 {
        let ans = build_array(&perms[((check + i) % 20) as usize]);
        check = (check * 31 + ans[(check % 1000) as usize] + ans.len() as i64) % 1000000007;
    }
    println!("500000 calls: checksum {}", check);
}
