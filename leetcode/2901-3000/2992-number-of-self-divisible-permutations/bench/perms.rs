// LeetCode #2992: Number of Self-Divisible Permutations -- the bench
// twin of perms.kara: ★ over every n from 1 to 12, 3000 rounds.

fn gcd(a: i64, b: i64) -> i64 {
    if b == 0 { a } else { gcd(b, a % b) }
}

fn self_divisible_permutation_count(n: i64) -> i64 {
    let full = 1usize << n;
    let mut ways = vec![0i64; full];
    ways[0] = 1;
    for mask in 0..full {
        if ways[mask] == 0 {
            continue;
        }
        let place = mask.count_ones() as i64 + 1;
        for v in 1..n + 1 {
            if mask & (1 << (v - 1)) == 0 && gcd(v, place) == 1 {
                ways[mask | (1 << (v - 1))] += ways[mask];
            }
        }
    }
    ways[full - 1]
}

fn main() {
    let rounds = 3000i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for n in 1..13 {
            check = (check * 31 + self_divisible_permutation_count(n) + round) % 1000000007;
        }
    }
    println!("n from 1 to 12, {} rounds: checksum {}", rounds, check);
}
