// LeetCode #1968 bench: ten lists of 10^5 distinct values from 0 to 10^5,
// in random orders, drawn once; then 100 calls of the ★ arm, each on the
// list the checksum so far picks, the answer folded into the checksum.

fn rearrange_array(nums: &[i64]) -> Vec<i64> {
    // sorted, then each pair after the first swapped, which zigzags the
    // values: every middle element is above both neighbours or below both,
    // so with distinct values none is their average
    let mut a = nums.to_vec();
    a.sort();
    let mut i = 1;
    while i + 1 < a.len() {
        a.swap(i, i + 1);
        i += 2;
    }
    a
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1968;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut pool: Vec<i64> = (0..100001).collect();
        for i in (1..100001i64).rev() {
            let j = next_random(&mut seed) % (i + 1);
            pool.swap(i as usize, j as usize);
        }
        pool.truncate(100000);
        lists.push(pool);
    }
    let mut check: i64 = 0;
    for _ in 0..100 {
        let a = rearrange_array(&lists[(check % 10) as usize]);
        for &x in a.iter() {
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("100 calls: checksum {}", check);
}
