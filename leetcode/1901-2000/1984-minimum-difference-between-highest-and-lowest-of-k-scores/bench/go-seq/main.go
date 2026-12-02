// LeetCode #1984 bench: ten arrays of 1000 scores from 0 to 10^5 drawn
// once; then 20000 calls of the ★ arm, each on the array and with the k
// the checksum so far picks.

package main

import (
	"fmt"
	"math"
	"slices"
)

func minimumDifference(nums []int64, k int) int64 {
	// the scores sorted; the k closest scores are then some run of k in a
	// row, and the run's spread is its last less its first, so the least
	// over every start
	sorted := slices.Clone(nums)
	slices.Sort(sorted)
	best := int64(math.MaxInt64)
	for i := 0; i < len(sorted)-k+1; i++ {
		best = min(best, sorted[i+k-1]-sorted[i])
	}
	return best
}

var seed int64 = 1984

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	sets := [][]int64{}
	for s := 0; s < 10; s++ {
		nums := make([]int64, 1000)
		for i := range nums {
			a := nextRandom()
			b := nextRandom()
			nums[i] = (a*32768 + b) % 100001
		}
		sets = append(sets, nums)
	}
	var check int64
	for c := 0; c < 20000; c++ {
		k := int(1 + check%1000)
		check = (check*31 + minimumDifference(sets[check%10], k) + 1) % 1000000007
	}
	fmt.Printf("20000 calls: checksum %d\n", check)
}
