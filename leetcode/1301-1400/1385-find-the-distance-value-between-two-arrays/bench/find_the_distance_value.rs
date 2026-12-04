// LeetCode #1385 bench -- Rust: the ★ arm: arr2 sorted, then for each
// value of arr1 the first value of arr2 at or past x - d found by binary
// search; x counts when there is none or it lies past x + d.

fn find_the_distance_value(arr1: &[i32], arr2: &[i32], d: i32) -> i32 {
    let mut sorted = arr2.to_vec();
    sorted.sort();
    let mut count = 0;
    for &x in arr1 {
        let at = sorted.partition_point(|&y| y < x - d);
        if at == sorted.len() || sorted[at] > x + d {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 500;
    let mut seed: i64 = 1385;
    let mut arr1: Vec<i32> = Vec::new();
    let mut arr2: Vec<i32> = Vec::new();
    for _ in 0..n {
        arr1.push((next_random(&mut seed) % 2001 - 1000) as i32);
        arr2.push((next_random(&mut seed) % 2001 - 1000) as i32);
    }
    let mut check: i64 = 0;
    for _ in 0..40000 {
        seed = (seed + check) % 2147483648;
        let i = (next_random(&mut seed) % n) as usize;
        arr1[i] = (next_random(&mut seed) % 2001 - 1000) as i32;
        let j = (next_random(&mut seed) % n) as usize;
        arr2[j] = (next_random(&mut seed) % 2001 - 1000) as i32;
        let d = next_random(&mut seed) % 101;
        check = (check * 131 + find_the_distance_value(&arr1, &arr2, d as i32) as i64) % 1000000007;
    }
    println!("40000 rounds over 500 by 500 values: checksum {}", check);
}
