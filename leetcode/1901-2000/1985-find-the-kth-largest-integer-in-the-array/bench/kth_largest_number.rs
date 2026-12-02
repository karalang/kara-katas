// LeetCode #1985 bench: ten arrays of 10^4 numbers of 1 to 100 digits
// drawn once; then 300 calls of the ★ arm, each on the array and with the
// k the checksum so far picks, the answer's digits folded into the
// checksum.

fn kth_largest_number(nums: &[String], k: usize) -> String {
    // the numbers sorted from the largest down without reading them as
    // integers, which 100 digits would overflow: with no leading zeros a
    // longer number is the larger, and two of one length compare as text
    let mut sorted = nums.to_vec();
    sorted.sort_by(|a, b| b.len().cmp(&a.len()).then(b.cmp(a)));
    sorted[k - 1].clone()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1985;
    let mut sets: Vec<Vec<String>> = Vec::new();
    for _ in 0..10 {
        let mut nums: Vec<String> = Vec::new();
        for _ in 0..10000 {
            let len = 1 + next_random(&mut seed) % 100;
            let mut s = String::new();
            for i in 0..len {
                let low = if i == 0 && len > 1 { 1 } else { 0 };
                s.push_str(&(low + next_random(&mut seed) % (10 - low)).to_string());
            }
            nums.push(s);
        }
        sets.push(nums);
    }
    let mut check: i64 = 0;
    for _ in 0..300 {
        let k = (1 + check % 10000) as usize;
        let answer = kth_largest_number(&sets[(check % 10) as usize], k);
        for b in answer.bytes() {
            check = (check * 31 + b as i64) % 1000000007;
        }
    }
    println!("300 calls: checksum {}", check);
}
