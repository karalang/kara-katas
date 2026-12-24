// LeetCode #3468 bench -- Go: the star arm (the
// feasible shifts are the intersection of the per-bound
// shift intervals, folded to its two ends) on 10 random
// cases of n = 100000 (the constraint maximum) from the
// LCG. Each case draws a slack base in 0..49999, then
// per position an original value near 5 * 10^8 and a
// bound around it with slack base + 0..99 on each side,
// so the answer is about twice the base. The checksum
// folds in each answer.
package main

import "fmt"

func countArrays(original []int64, bounds [][]int64) int64 {
	lo := int64(-1000000000000)
	hi := int64(1000000000000)
	for i, x := range original {
		if bounds[i][0]-x > lo {
			lo = bounds[i][0] - x
		}
		if bounds[i][1]-x < hi {
			hi = bounds[i][1] - x
		}
	}
	if hi-lo+1 > 0 {
		return hi - lo + 1
	}
	return 0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3468
	var check int64
	for c := 0; c < 10; c++ {
		base := nextRandom(&seed) % 50000
		original := make([]int64, 0, 100000)
		bounds := make([][]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			x := 500000000 + nextRandom(&seed)%1000000
			original = append(original, x)
			a := base + nextRandom(&seed)%100
			d := base + nextRandom(&seed)%100
			bounds = append(bounds, []int64{x - a, x + d})
		}
		check = (check*131 + countArrays(original, bounds)) % 1000000007
	}
	fmt.Printf("10 random cases: checksum %d\n", check)
}
