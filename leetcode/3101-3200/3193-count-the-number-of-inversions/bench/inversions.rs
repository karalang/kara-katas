// Mirror of inversions.kara (the ★ arm) and its bench.

const MOD: i64 = 1000000007;

fn number_of_permutations(n: usize, requirements: &[[i64; 2]]) -> i64 {
    let mut need = vec![-1i64; n];
    for r in requirements {
        need[r[0] as usize] = r[1];
    }
    let top = requirements.iter().map(|r| r[1]).max().unwrap() as usize;
    let mut ways = vec![0i64; top + 1];
    ways[0] = if need[0] > 0 { 0 } else { 1 };
    for i in 1..n {
        let mut prefix = vec![0i64; top + 2];
        for j in 0..=top {
            prefix[j + 1] = (prefix[j] + ways[j]) % MOD;
        }
        for j in 0..=top {
            let low = j.saturating_sub(i);
            ways[j] = (prefix[j + 1] - prefix[low] + MOD) % MOD;
        }
        if need[i] >= 0 {
            for j in 0..=top {
                if j as i64 != need[i] {
                    ways[j] = 0;
                }
            }
        }
    }
    ways[need[n - 1] as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(n: usize, swaps: i64, spoil: bool, seed: &mut i64) -> Vec<[i64; 2]> {
    let mut perm: Vec<i64> = (0..n as i64).collect();
    for _ in 0..swaps {
        let i = (next_random(seed) % (n as i64 - 1)) as usize;
        perm.swap(i, i + 1);
    }
    let mut requirements: Vec<[i64; 2]> = Vec::new();
    let mut inversions = 0;
    for end in 0..n {
        inversions += (0..end).filter(|&k| perm[k] > perm[end]).count() as i64;
        if end == n - 1 || next_random(seed) % 3 == 0 {
            requirements.push([end as i64, inversions]);
        }
    }
    if spoil {
        let at = (next_random(seed) % requirements.len() as i64) as usize;
        requirements[at][1] += 1;
    }
    requirements
}

fn main() {
    let mut seed = 3193;
    let cases: Vec<Vec<[i64; 2]>> = (0..40).map(|t| draw(300, 400, t % 4 == 3, &mut seed)).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..12 {
        for requirements in cases.iter() {
            let ways = number_of_permutations(300, requirements);
            total += ways;
            check = (check * 31 + ways) % 1000000007;
        }
    }
    println!("40 cases of n = 300, 12 rounds: ways sum {}, checksum {}", total, check);
}
