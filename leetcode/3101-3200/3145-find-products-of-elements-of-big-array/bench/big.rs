// LeetCode #3145 -- the ★ arm in Rust: a product of powers of two is 2
// to the sum of their exponents; the sum over the first k elements comes
// from the numbers below n, found by binary search on their set bits,
// plus the lowest bits of n itself.

fn below(n: i64) -> (i64, i64) {
    let mut bits = 0i64;
    let mut positions = 0i64;
    for b in 0..50i64 {
        let run = 1i64 << b;
        let set = (n >> (b + 1)) * run + ((n % (2 * run)) - run).max(0);
        bits += set;
        positions += set * b;
    }
    (bits, positions)
}

fn exponent_sum(k: i64) -> i64 {
    let (mut low, mut high) = (0i64, 1i64 << 50);
    while low < high {
        let mid = (low + high + 1) / 2;
        if below(mid).0 <= k {
            low = mid;
        } else {
            high = mid - 1;
        }
    }
    let (bits, mut sum) = below(low);
    let mut left = k - bits;
    let mut b = 0i64;
    while left > 0 {
        if (low >> b) & 1 == 1 {
            sum += b;
            left -= 1;
        }
        b += 1;
    }
    sum
}

fn power_of_two(exponent: i64, modulus: i64) -> i64 {
    let mut result = 1 % modulus;
    let mut base = 2 % modulus;
    let mut e = exponent;
    while e > 0 {
        if e % 2 == 1 {
            result = result * base % modulus;
        }
        base = base * base % modulus;
        e /= 2;
    }
    result
}

fn find_products_of_elements(queries: &[[i64; 3]]) -> Vec<i64> {
    queries.iter().map(|q| power_of_two(exponent_sum(q[1] + 1) - exponent_sum(q[0]), q[2])).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> i64 {
    let mut value = 0i64;
    for _ in 0..4 {
        value = value * 32768 + next_random(seed);
    }
    value % top
}

fn main() {
    let mut seed = 3145i64;
    let far = 1000000000000000i64;
    let mut batches: Vec<Vec<[i64; 3]>> = Vec::new();
    for _ in 0..4 {
        let queries: Vec<[i64; 3]> = (0..500)
            .map(|_| {
                let from = draw(far + 1, &mut seed);
                let to = (from + draw(far, &mut seed)).min(far);
                [from, to, 1 + draw(100000, &mut seed)]
            })
            .collect();
        batches.push(queries);
    }
    let mut check = 0i64;
    for _ in 0..2 {
        for queries in batches.iter() {
            for a in find_products_of_elements(queries) {
                check = (check * 31 + a) % 1000000007;
            }
        }
    }
    println!("4 batches of 500 queries, 2 rounds: checksum {check}");
}
