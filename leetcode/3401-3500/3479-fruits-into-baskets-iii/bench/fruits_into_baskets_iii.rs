// LeetCode #3479 bench -- Rust: the star arm (iterative
// segment tree of basket-capacity maxima, descending to
// the leftmost fitting basket) on 10 random cases of
// n = 20000 from the LCG, fruits then baskets with values
// in 1..1000000000. The checksum folds in each answer.

fn num_of_unplaced_fruits(fruits: &[i64], baskets: &[i64]) -> i64 {
    let n = baskets.len();
    let mut size = 1usize;
    while size < n {
        size *= 2;
    }
    let mut tree: Vec<i64> = vec![0; 2 * size];
    tree[size..size + n].copy_from_slice(baskets);
    for node in (1..size).rev() {
        tree[node] = tree[2 * node].max(tree[2 * node + 1]);
    }
    let mut unplaced = 0i64;
    for &fruit in fruits {
        if tree[1] < fruit {
            unplaced += 1;
        } else {
            let mut at = 1usize;
            while at < size {
                at *= 2;
                if tree[at] < fruit {
                    at += 1;
                }
            }
            tree[at] = 0;
            at /= 2;
            while at >= 1 {
                tree[at] = tree[2 * at].max(tree[2 * at + 1]);
                if at == 1 {
                    break;
                }
                at /= 2;
            }
        }
    }
    unplaced
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3479;
    let mut check: i64 = 0;
    for _c in 0..10 {
        let mut fruits: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            fruits.push(1 + next_random(&mut seed) % 1000000000);
        }
        let mut baskets: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            baskets.push(1 + next_random(&mut seed) % 1000000000);
        }
        check = (check * 131 + num_of_unplaced_fruits(&fruits, &baskets)) % 1000000007;
    }
    println!("10 random cases: checksum {}", check);
}
