// LeetCode #2935 bench -- mirror of xor.kara: the sorted numbers' window
// held in a 20-bit binary trie with counts.
const BITS: i64 = 20;

fn maximum_strong_pair_xor(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut child: Vec<[usize; 2]> = vec![[0, 0]];
    let mut count: Vec<i64> = vec![0];
    let mut best = 0;
    let mut left = 0;
    for j in 0..sorted.len() {
        let mut node = 0;
        for b in (0..BITS).rev() {
            let bit = ((sorted[j] >> b) & 1) as usize;
            if child[node][bit] == 0 {
                child.push([0, 0]);
                count.push(0);
                child[node][bit] = child.len() - 1;
            }
            node = child[node][bit];
            count[node] += 1;
        }
        while 2 * sorted[left] < sorted[j] {
            let mut node = 0;
            for b in (0..BITS).rev() {
                node = child[node][((sorted[left] >> b) & 1) as usize];
                count[node] -= 1;
            }
            left += 1;
        }
        let mut node = 0;
        let mut got = 0;
        for b in (0..BITS).rev() {
            let want = 1 - ((sorted[j] >> b) & 1) as usize;
            let next = child[node][want];
            if next != 0 && count[next] > 0 {
                got |= 1 << b;
                node = next;
            } else {
                node = child[node][1 - want];
            }
        }
        best = best.max(got);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 40;
    let rounds = 2;
    let mut seed = 2935;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..50000)
            .map(|_| {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                1 + (a * 32768 + b) % 1048575
            })
            .collect();
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + maximum_strong_pair_xor(nums) + round) % 1000000007;
        }
    }
    println!("{} arrays of 50000, {} rounds: checksum {}", count, rounds, check);
}
