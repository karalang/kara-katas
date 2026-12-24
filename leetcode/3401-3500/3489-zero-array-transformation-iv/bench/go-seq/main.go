// LeetCode #3489 bench -- Go: the star arm (one
// subset-sum bitset per index, bits |= bits << val
// per covering query, first prefix whose target
// bits are all set) on 200 random instances of
// n = 10 values in 900..=1000 with q = 1000 queries
// (l in 0..2, r in 7..9, val in 1..=10;
// wide ranges so edge indices are covered often
// enough to reach values near 1000) from the LCG
// (seed 3489).
// Generation is inside the timed region. The
// checksum folds in each answer (plus one, for -1).
package main

import "fmt"

func allReached(nums []int64, bits [][]uint64) bool {
	for i, target := range nums {
		if (bits[i][target/64]>>(target%64))&1 == 0 {
			return false
		}
	}
	return true
}

func minZeroArray(nums []int64, queries [][3]int64) int64 {
	bits := make([][]uint64, len(nums))
	words := make([]int, len(nums))
	for i, target := range nums {
		w := int((target + 64) / 64)
		row := make([]uint64, w)
		row[0] = 1
		bits[i] = row
		words[i] = w
	}
	if allReached(nums, bits) {
		return 0
	}
	for qi, query := range queries {
		l, r, val := query[0], query[1], query[2]
		for i := l; i <= r; i++ {
			for w := words[i] - 1; w >= 0; w-- {
				shifted := bits[i][w] << val
				if w > 0 {
					shifted |= bits[i][w-1] >> (64 - val)
				}
				bits[i][w] |= shifted
			}
			excess := int64(words[i])*64 - (nums[i] + 1)
			if excess > 0 {
				bits[i][words[i]-1] &= (uint64(1) << (64 - excess)) - 1
			}
		}
		if allReached(nums, bits) {
			return int64(qi) + 1
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3489
	var check int64
	for c := 0; c < 200; c++ {
		nums := make([]int64, 0, 10)
		for i := 0; i < 10; i++ {
			nums = append(nums, 900+nextRandom(&seed)%101)
		}
		queries := make([][3]int64, 0, 1000)
		for i := 0; i < 1000; i++ {
			l := nextRandom(&seed) % 3
			r := 7 + nextRandom(&seed)%3
			val := 1 + nextRandom(&seed)%10
			queries = append(queries, [3]int64{l, r, val})
		}
		check = (check*131 + minZeroArray(nums, queries) + 1) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
