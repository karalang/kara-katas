// LeetCode #2979: Most Expensive Item That Can Not Be Bought -- the bench
// twin of item.kara: Sylvester's p * q - p - q, each call's pair chosen
// by the checksum so far.

fn most_expensive_item(prime_one: i64, prime_two: i64) -> i64 {
    prime_one * prime_two - prime_one - prime_two
}

fn main() {
    let calls = 10000000;
    let mut composite = vec![false; 10000];
    let mut primes: Vec<i64> = Vec::new();
    for p in 2..10000usize {
        if !composite[p] {
            primes.push(p as i64);
            let mut m = p * p;
            while m < 10000 {
                composite[m] = true;
                m += p;
            }
        }
    }
    let mut pairs: Vec<(i64, i64)> = Vec::new();
    for &a in &primes {
        for &b in &primes {
            if a != b && a * b < 100000 {
                pairs.push((a, b));
            }
        }
    }
    let mut check: i64 = 0;
    for _ in 0..calls {
        let (a, b) = pairs[(check % pairs.len() as i64) as usize];
        check = (check * 31 + most_expensive_item(a, b)) % 1000000007;
    }
    println!("{} calls over {} pairs: checksum {}", calls, pairs.len(), check);
}
