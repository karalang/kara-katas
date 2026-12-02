// LeetCode #3109 bench -- the ★ arm: place by place, the unused
// values smaller than perm[i], counted with a Fenwick tree over the
// values, each weighted by (n - 1 - i)!.

const MOD: i64 = 1000000007;

fn get_permutation_index(perm: &[i64]) -> i64 {
    let n = perm.len();
    let mut factorial: Vec<i64> = vec![1; n + 1];
    for i in 1..=n {
        factorial[i] = factorial[i - 1] * i as i64 % MOD;
    }
    let mut tree: Vec<i64> = vec![0; n + 1];
    let mut index = 0;
    for (i, &value) in perm.iter().enumerate() {
        let mut used = 0;
        let mut at = value as usize - 1;
        while at > 0 {
            used += tree[at];
            at -= at & at.wrapping_neg();
        }
        let smaller = value - 1 - used;
        index = (index + smaller * factorial[n - 1 - i]) % MOD;
        let mut at = value as usize;
        while at <= n {
            tree[at] += 1;
            at += at & at.wrapping_neg();
        }
    }
    index
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn shuffled(n: i64, seed: &mut i64) -> Vec<i64> {
    let mut perm: Vec<i64> = (1..=n).collect();
    let mut i = n - 1;
    while i > 0 {
        let high = next_random(seed);
        let low = next_random(seed);
        let j = (high * 32768 + low) % (i + 1);
        perm.swap(i as usize, j as usize);
        i -= 1;
    }
    perm
}

fn main() {
    let (count, n) = (8, 200000);
    let mut seed = 3109;
    let cases: Vec<Vec<i64>> = (0..count).map(|_| shuffled(n, &mut seed)).collect();
    let mut check = 0;
    for perm in &cases {
        check = (check * 31 + get_permutation_index(perm)) % 1000000007;
    }
    println!("{} permutations of {} values: checksum {}", count, n, check);
}
