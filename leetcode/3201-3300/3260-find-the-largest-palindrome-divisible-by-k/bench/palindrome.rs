// LeetCode #3260 -- a greedy over the digit pairs, outermost first, with
// a table that says which remainders the pairs further in can still
// make. Pair i is the digit at i and its mirror at n - 1 - i, worth
// (10^i + 10^(n-1-i)) mod k for each unit of the digit, or just 10^i
// for the middle digit of an odd length. reach[i][r]: the pairs i and
// further in can sum to r mod k. Each pair takes the largest digit that
// leaves the rest a reachable remainder. O(n k)

fn largest_palindrome(n: usize, k: usize) -> String {
    let pairs = (n + 1) / 2;
    // power[i] = 10^i mod k
    let mut power: Vec<usize> = vec![1 % k; n];
    for i in 1..n {
        power[i] = power[i - 1] * 10 % k;
    }
    let weight: Vec<usize> =
        (0..pairs).map(|i| if i == n - 1 - i { power[i] } else { (power[i] + power[n - 1 - i]) % k }).collect();
    let mut reach: Vec<Vec<bool>> = vec![vec![false; k]; pairs + 1];
    reach[pairs][0] = true;
    for i in (0..pairs).rev() {
        for r in 0..k {
            if reach[i + 1][r] {
                for d in 0..10 {
                    reach[i][(r + d * weight[i]) % k] = true;
                }
            }
        }
    }
    let mut digits: Vec<usize> = vec![0; n];
    // the remainder the pairs from i on still have to make
    let mut need = 0;
    for i in 0..pairs {
        let mut d = 9;
        while !reach[i + 1][(need + k * 10 - d * weight[i]) % k] {
            d -= 1;
        }
        digits[i] = d;
        digits[n - 1 - i] = d;
        need = (need + k * 10 - d * weight[i]) % k;
    }
    digits.iter().map(|d| d.to_string()).collect::<Vec<String>>().join("")
}

fn fold(s: &str) -> i64 {
    // a hash of a long answer: its digits folded left to right
    s.chars().fold(0, |h, c| (h * 131 + c.to_digit(10).unwrap() as i64 + 1) % 1000000007)
}

fn main() {
    // every k from 1 to 9 at 100000 digits, the constraints' most, and
    // the three lengths below it
    let mut check = 0i64;
    let mut nines = 0i64;
    for &n in &[100000usize, 99999, 99998, 99997] {
        for k in 1..10 {
            let s = largest_palindrome(n, k);
            nines += s.chars().filter(|&c| c == '9').count() as i64;
            check = (check * 31 + fold(&s)) % 1000000007;
        }
    }
    println!("9 divisors at 4 lengths: {} nines, checksum {}", nines, check);
}
