// LeetCode #3141 -- the ★ arm in Rust: m less the fewest bit flips from
// each value to the complement of some value, found by one breadth-first
// search over all 2^m masks from every complement at once.

fn max_hamming_distances(nums: &[i64], m: i64) -> Vec<i64> {
    let size = 1usize << m;
    let full = (size - 1) as i64;
    let mut flips: Vec<i64> = vec![-1; size];
    let mut queue: Vec<usize> = Vec::new();
    for &x in nums {
        let target = (x ^ full) as usize;
        if flips[target] == -1 {
            flips[target] = 0;
            queue.push(target);
        }
    }
    let mut head = 0;
    while head < queue.len() {
        let mask = queue[head];
        head += 1;
        for bit in 0..m {
            let next = mask ^ (1usize << bit);
            if flips[next] == -1 {
                flips[next] = flips[mask] + 1;
                queue.push(next);
            }
        }
    }
    nums.iter().map(|&x| m - flips[x as usize]).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3141i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for width in 14..=17 {
        let nums: Vec<i64> = (0..100000)
            .map(|_| {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                (a * 32768 + b) % (1i64 << width)
            })
            .collect();
        cases.push(nums);
    }
    let mut check = 0i64;
    for _ in 0..6 {
        for nums in cases.iter() {
            for a in max_hamming_distances(nums, 17) {
                check = (check * 31 + a) % 1000000007;
            }
        }
    }
    println!("4 arrays of 100000 values of 17 bits, 6 rounds: checksum {check}");
}
