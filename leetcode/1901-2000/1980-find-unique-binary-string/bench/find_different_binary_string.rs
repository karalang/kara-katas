// LeetCode #1980 bench: ten lists of 16 different strings of 16 random
// bits drawn once; then 5 * 10^6 calls of the ★ arm, each on the list the
// checksum so far picks, the answer read as a number into the checksum.
use std::collections::HashSet;

fn find_different_binary_string(nums: &[String]) -> String {
    // Cantor's diagonal: the answer's `i`-th bit is the opposite of the
    // `i`-th string's `i`-th bit, so it differs from every string in one
    // place at least
    let mut answer = String::new();
    for i in 0..nums.len() {
        let bit = nums[i].as_bytes()[i];
        answer.push(if bit == b'0' { '1' } else { '0' });
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1980;
    let mut lists: Vec<Vec<String>> = Vec::new();
    for _ in 0..10 {
        let mut seen: HashSet<String> = HashSet::new();
        let mut list: Vec<String> = Vec::new();
        while list.len() < 16 {
            let mut s = String::new();
            for _ in 0..16 {
                s.push(if next_random(&mut seed) % 2 == 1 { '1' } else { '0' });
            }
            if seen.insert(s.clone()) {
                list.push(s);
            }
        }
        lists.push(list);
    }
    let mut check: i64 = 0;
    for _ in 0..5000000 {
        let answer = find_different_binary_string(&lists[(check % 10) as usize]);
        let mut value: i64 = 0;
        for b in answer.bytes() {
            value = value * 2 + (b - b'0') as i64;
        }
        check = (check * 31 + value) % 1000000007;
    }
    println!("5000000 calls: checksum {}", check);
}
