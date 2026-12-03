// LeetCode #3261 -- a sliding window gives, for each right end i, the
// smallest left end left[i] whose substring to i satisfies the
// k-constraint; left never moves back. In a range [l, r] the right ends
// whose left[i] falls before l count every start from l, i - l + 1 of
// them, and they come first since left only grows; the rest count
// i - left[i] + 1, summed from a prefix table. A binary search finds
// the boundary. O(n + q log n)

fn count_k_constraint_substrings(s: &str, k: i64, queries: &[Vec<i64>]) -> Vec<i64> {
    let digits: Vec<char> = s.chars().collect();
    let n = digits.len();
    let mut left: Vec<i64> = vec![0; n];
    // prefix[i]: the sum of i - left[i] + 1 over right ends before i
    let mut prefix: Vec<i64> = vec![0; n + 1];
    let mut count = [0i64, 0];
    let mut start = 0usize;
    for i in 0..n {
        count[if digits[i] == '1' { 1 } else { 0 }] += 1;
        while count[0] > k && count[1] > k {
            count[if digits[start] == '1' { 1 } else { 0 }] -= 1;
            start += 1;
        }
        left[i] = start as i64;
        prefix[i + 1] = prefix[i] + (i - start + 1) as i64;
    }
    let mut answers: Vec<i64> = Vec::new();
    for query in queries {
        let (l, r) = (query[0], query[1]);
        // the first right end in l .. r whose left end is at or after l
        let mut low = l;
        let mut high = r + 1;
        while low < high {
            let middle = (low + high) / 2;
            if left[middle as usize] >= l {
                high = middle;
            } else {
                low = middle + 1;
            }
        }
        let cut = low;
        // right ends l .. cut - 1 count 1, 2, .., cut - l starts
        let length = cut - l;
        answers.push(length * (length + 1) / 2 + prefix[(r + 1) as usize] - prefix[cut as usize]);
    }
    answers
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn digits(count: usize, one_in: i64, seed: &mut i64) -> String {
    // each digit a 1 one time in one_in, else a 0
    let mut s = String::new();
    for _ in 0..count {
        s.push(if next_random(seed) % one_in == 0 { '1' } else { '0' });
    }
    s
}

fn random_queries(n: i64, count: usize, seed: &mut i64) -> Vec<Vec<i64>> {
    // count ranges [l, r] inside 0 .. n - 1; a bound is drawn from two
    // random numbers, since one reaches only 32767
    (0..count)
        .map(|_| {
            let x = next_random(seed);
            let y = next_random(seed);
            let a = (x * 32768 + y) % n;
            let x = next_random(seed);
            let y = next_random(seed);
            let b = (x * 32768 + y) % n;
            vec![a.min(b), a.max(b)]
        })
        .collect()
}

fn main() {
    // 12 strings of 100000 digits with 100000 ranges each, the
    // constraints' most, a 1 one time in 1 to 4, k from 1 to 100, all
    // drawn before any is answered
    let mut seed = 3261;
    let mut cases: Vec<(String, i64, Vec<Vec<i64>>)> = Vec::new();
    for _ in 0..12 {
        let one_in = 1 + next_random(&mut seed) % 4;
        let s = digits(100000, one_in, &mut seed);
        let k = 1 + next_random(&mut seed) % 100;
        cases.push((s, k, random_queries(100000, 100000, &mut seed)));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (s, k, queries) in &cases {
        for a in count_k_constraint_substrings(s, *k, queries) {
            total += a;
            check = (check * 31 + a) % 1000000007;
        }
    }
    println!("12 strings of 100000 digits, 100000 ranges each: substring sum {}, checksum {}", total, check);
}
