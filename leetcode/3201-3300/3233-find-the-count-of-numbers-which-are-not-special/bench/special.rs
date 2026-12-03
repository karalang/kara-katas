// LeetCode #3233 -- a number has exactly two proper divisors only when
// it is the square of a prime, 1 and the prime. So the answer is the
// size of the range less the primes p with l <= p * p <= r, found with
// a sieve of Eratosthenes up to the square root of r.
// O(sqrt(r) log log r)

fn root(x: i64) -> i64 {
    let mut k = (x as f64).sqrt() as i64;
    while k * k > x {
        k -= 1;
    }
    while (k + 1) * (k + 1) <= x {
        k += 1;
    }
    k
}

fn non_special_count(l: i64, r: i64) -> i64 {
    let top = root(r);
    let mut prime = vec![true; (top + 1) as usize];
    let mut special = 0;
    for p in 2..=top {
        if prime[p as usize] {
            if p * p >= l {
                special += 1;
            }
            let mut m = p * p;
            while m <= top {
                prime[m as usize] = false;
                m += p;
            }
        }
    }
    r - l + 1 - special
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3233;
    let mut ranges: Vec<(i64, i64)> = Vec::new();
    for _ in 0..40 {
        let x = next_random(&mut seed);
        let a = 1 + (x * 32768 + next_random(&mut seed)) % 1000000000;
        let x = next_random(&mut seed);
        let b = 1 + (x * 32768 + next_random(&mut seed)) % 1000000000;
        ranges.push((a.min(b), a.max(b)));
    }
    let mut total = 0;
    let mut check: i64 = 0;
    for _ in 0..70 {
        for &(l, r) in ranges.iter() {
            let count = non_special_count(l, r);
            total += count;
            check = (check * 31 + count % 1000003) % 1000000007;
        }
    }
    println!("40 ranges, 70 rounds: count sum {total}, checksum {check}");
}
