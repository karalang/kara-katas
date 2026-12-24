// LeetCode #3494 bench -- Rust: the star arm
// (prefix skills and the gap between consecutive
// potions, the gap being the maximum over wizards
// i of mana[j] * pref[i + 1] - mana[j + 1] *
// pref[i], plus the last potion's run) on 20
// random instances of n = 400 wizards and m = 400
// potions, skill then mana values in 1..=5000
// from the LCG (seed 3494). Each case runs the
// full 399 x 400 gap scan at constraint-scale
// values, so the scan dominates the 800 draws of
// generation, which is inside the timed region.
// The checksum folds in each answer.

fn minimum_time(skill: &[i64], mana: &[i64]) -> i64 {
    let n = skill.len();
    let mut pref: Vec<i64> = Vec::with_capacity(n + 1);
    pref.push(0);
    for s in skill {
        let next = pref[pref.len() - 1] + s;
        pref.push(next);
    }
    let mut total = pref[n] * mana[mana.len() - 1];
    for j in 0..mana.len() - 1 {
        let mut gap = i64::MIN;
        for i in 1..=n {
            let term = mana[j] * pref[i] - mana[j + 1] * pref[i - 1];
            if term > gap {
                gap = term;
            }
        }
        total += gap;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3494;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut skill: Vec<i64> = Vec::new();
        for _i in 0..400 {
            skill.push(1 + next_random(&mut seed) % 5000);
        }
        let mut mana: Vec<i64> = Vec::new();
        for _j in 0..400 {
            mana.push(1 + next_random(&mut seed) % 5000);
        }
        check = (check * 131 + minimum_time(&skill, &mana)) % 1000000007;
    }
    println!("20 random cases: checksum {}", check);
}
