// LeetCode #3477 bench -- Rust: the star arm (a segment
// tree of basket capacities; each fruit descends to the
// leftmost leaf whose capacity fits it, or is unplaced
// when the root maximum is too small) on 50 random
// cases of n = 20000 from the LCG, fruits then baskets,
// values in 1..1000, scaled far beyond the n <= 100
// constraint so the work is measurable. The checksum
// folds in each unplaced count.

fn num_of_unplaced_fruits(fruits: &[i64], baskets: &[i64]) -> i64 {
    let n = baskets.len();
    let mut size = 1;
    while size < n {
        size *= 2;
    }
    let mut tree: Vec<i64> = vec![0; 2 * size];
    for i in 0..n {
        tree[size + i] = baskets[i];
    }
    let mut node = size - 1;
    while node >= 1 {
        tree[node] = tree[2 * node].max(tree[2 * node + 1]);
        node -= 1;
    }
    let mut unplaced = 0;
    for &fruit in fruits {
        if tree[1] < fruit {
            unplaced += 1;
            continue;
        }
        let mut node = 1;
        while node < size {
            node *= 2;
            if tree[node] < fruit {
                node += 1;
            }
        }
        tree[node] = 0;
        node /= 2;
        while node >= 1 {
            tree[node] = tree[2 * node].max(tree[2 * node + 1]);
            node /= 2;
        }
    }
    unplaced
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3477;
    let mut check: i64 = 0;
    for _c in 0..50 {
        let mut fruits: Vec<i64> = Vec::new();
        let mut baskets: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            fruits.push(1 + next_random(&mut seed) % 1000);
        }
        for _i in 0..20000 {
            baskets.push(1 + next_random(&mut seed) % 1000);
        }
        check = (check * 131 + num_of_unplaced_fruits(&fruits, &baskets)) % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
