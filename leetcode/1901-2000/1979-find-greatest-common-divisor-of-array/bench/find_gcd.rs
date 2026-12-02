// LeetCode #1979 bench: ten lists of 1000 values up to 1000, each the
// multiples of its own factor, drawn once; then 250000 calls of the ★ arm,
// each on the list the checksum so far picks.

fn find_gcd(nums: &[i64]) -> i64 {
    // the smallest and the largest in one walk, then Euclid's algorithm,
    // the larger replaced by the remainder until it is zero
    let mut small = nums[0];
    let mut large = nums[0];
    for &x in nums {
        small = small.min(x);
        large = large.max(x);
    }
    let (mut a, mut b) = (large, small);
    while b != 0 {
        let r = a % b;
        a = b;
        b = r;
    }
    a
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1979;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let factor = 1 + next_random(&mut seed) % 30;
        let list: Vec<i64> = (0..1000).map(|_| factor * (1 + next_random(&mut seed) % (1000 / factor))).collect();
        lists.push(list);
    }
    let mut check: i64 = 0;
    for _ in 0..250000 {
        check = (check * 31 + find_gcd(&lists[(check % 10) as usize])) % 1000000007;
    }
    println!("250000 calls: checksum {}", check);
}
