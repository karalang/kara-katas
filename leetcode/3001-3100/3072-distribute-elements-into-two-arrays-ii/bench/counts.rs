// LeetCode #3072 bench -- the ★ arm: the values ranked by a sorted copy
// without repeats, one Fenwick tree of counts per array, and
// greaterCount as the length minus the count up to the value's rank.

fn add(tree: &mut [i64], rank: usize) {
    let mut i = rank;
    while i < tree.len() {
        tree[i] += 1;
        i += i & i.wrapping_neg();
    }
}

fn at_most(tree: &[i64], rank: usize) -> i64 {
    let mut i = rank;
    let mut sum = 0;
    while i > 0 {
        sum += tree[i];
        i -= i & i.wrapping_neg();
    }
    sum
}

fn result_array(nums: &[i64]) -> Vec<i64> {
    let mut ranks = nums.to_vec();
    ranks.sort();
    ranks.dedup();
    let rank_of = |v: i64| ranks.partition_point(|&r| r < v) + 1;
    let mut tree1 = vec![0i64; ranks.len() + 1];
    let mut tree2 = vec![0i64; ranks.len() + 1];
    let mut arr1 = vec![nums[0]];
    let mut arr2 = vec![nums[1]];
    add(&mut tree1, rank_of(nums[0]));
    add(&mut tree2, rank_of(nums[1]));
    for &v in &nums[2..] {
        let r = rank_of(v);
        let greater1 = arr1.len() as i64 - at_most(&tree1, r);
        let greater2 = arr2.len() as i64 - at_most(&tree2, r);
        if greater1 > greater2 || (greater1 == greater2 && arr1.len() <= arr2.len()) {
            arr1.push(v);
            add(&mut tree1, r);
        } else {
            arr2.push(v);
            add(&mut tree2, r);
        }
    }
    arr1.extend(arr2);
    arr1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (8, 100000);
    let mut seed = 3072i64;
    let arrays: Vec<Vec<i64>> = (0..count)
        .map(|_| {
            (0..n)
                .map(|_| {
                    let hi = next_random(&mut seed);
                    1 + (hi * 32768 + next_random(&mut seed)) % 1000000000
                })
                .collect()
        })
        .collect();
    let mut check = 0i64;
    for nums in &arrays {
        for (i, v) in result_array(nums).iter().enumerate() {
            check = (check * 31 + v % 1000003 * (i as i64 + 1)) % 1000000007;
        }
    }
    println!("{count} arrays of {n} values: checksum {check}");
}
