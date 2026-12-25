// Bench for LeetCode #3577: the star arm
// on 50 cases of n = 100000, generated in
// the loop from the LCG (seed 3577,
// continuing across cases):
// complexity[0] = 1 and each tail value
// is 2 + draw % 1000000, so every case is
// unblocked and the scan plus the
// (n - 1)! factorial loop both run in
// full. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + got % 1000000007) %
// 1000000007 and prints "50 cases:
// checksum N".

package main

import "fmt"

func countPermutations(complexity []int64) int64 {
	n := len(complexity)
	for i := 1; i < n; i++ {
		if complexity[i] <= complexity[0] {
			return 0
		}
	}
	ans := int64(1)
	for i := 2; i < n; i++ {
		ans = ans * int64(i) % 1000000007
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3577)
	var check int64
	for c := 0; c < 50; c++ {
		complexity := make([]int64, 0, 100000)
		complexity = append(complexity, 1)
		for i := 1; i < 100000; i++ {
			complexity = append(complexity,
				2+nextRandom(&seed)%1000000)
		}
		got := countPermutations(complexity)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("50 cases: checksum %d\n", check)
}
