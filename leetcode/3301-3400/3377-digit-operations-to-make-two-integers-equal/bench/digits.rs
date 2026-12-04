// LeetCode #3377 -- the bench in Rust, the ★ arm: every number of n's
// width is a node, joined to the numbers one digit step away; entering a
// node costs its value, and primes are walls. The cheapest walk from n to m
// by Dijkstra over a `BinaryHeap` of `Reverse` pairs, the primes from a
// sieve.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn sieve(limit: i64) -> Vec<bool> {
    let mut prime = vec![true; limit as usize];
    prime[0] = false;
    prime[1] = false;
    let mut p = 2;
    while p * p < limit {
        if prime[p as usize] {
            let mut q = p * p;
            while q < limit {
                prime[q as usize] = false;
                q += p;
            }
        }
        p += 1;
    }
    prime
}

fn min_operations(n: i64, m: i64) -> i64 {
    let mut limit = 10;
    while limit <= n {
        limit *= 10;
    }
    let prime = sieve(limit);
    if prime[n as usize] || prime[m as usize] {
        return -1;
    }
    let mut cost: Vec<i64> = vec![i64::MAX; limit as usize];
    cost[n as usize] = n;
    let mut queue: BinaryHeap<Reverse<(i64, i64)>> = BinaryHeap::new();
    queue.push(Reverse((n, n)));
    while let Some(Reverse((c, u))) = queue.pop() {
        if u == m {
            return c;
        }
        if c > cost[u as usize] {
            continue;
        }
        let mut place = 1;
        while place < limit {
            let digit = u / place % 10;
            for step in [-1i64, 1] {
                if (step < 0 && digit == 0) || (step > 0 && digit == 9) {
                    continue;
                }
                let v = u + step * place;
                if !prime[v as usize] && c + v < cost[v as usize] {
                    cost[v as usize] = c + v;
                    queue.push(Reverse((c + v, v)));
                }
            }
            place *= 10;
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // four digits, the constraints' most: 600 rounds, the r-th walking
    // between two numbers from 1000 to 9999 drawn for it
    let mut seed: i64 = 3377;
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..600 {
        let n = 1000 + next_random(&mut seed) % 9000;
        let m = 1000 + next_random(&mut seed) % 9000;
        let got = min_operations(n, m);
        total += got;
        check = (check * 31 + got + 1) % 1000000007;
    }
    println!("600 rounds over four digits: sum {}, checksum {}", total, check);
}
