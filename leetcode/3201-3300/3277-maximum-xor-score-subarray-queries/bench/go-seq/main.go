// LeetCode #3277 -- the bench, in Go, the same as xor.kara:
// score[i][j] = score[i][j-1] ^ score[i+1][j], best[i][j] the largest of
// score[i][j], best[i][j-1] and best[i+1][j]; each query one lookup.
package main

import "fmt"

func max64(a, b int64) int64 {
	if a > b {
		return a
	}
	return b
}

func maximumSubarrayXor(nums []int64, queries [][]int64) []int64 {
	n := len(nums)
	score := make([][]int64, n)
	best := make([][]int64, n)
	for i := range score {
		score[i] = make([]int64, n)
		best[i] = make([]int64, n)
	}
	for i := n - 1; i >= 0; i-- {
		score[i][i] = nums[i]
		best[i][i] = nums[i]
		for j := i + 1; j < n; j++ {
			score[i][j] = score[i][j-1] ^ score[i+1][j]
			best[i][j] = max64(score[i][j], max64(best[i][j-1], best[i+1][j]))
		}
	}
	answers := make([]int64, 0, len(queries))
	for _, q := range queries {
		answers = append(answers, best[q[0]][q[1]])
	}
	return answers
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 4 arrays of 2000 values below 2^31, the constraints' most, each
	// with 100000 random queries, all drawn before any is answered
	seed := int64(3277)
	arrays := [][]int64{}
	asked := [][][]int64{}
	for r := 0; r < 4; r++ {
		nums := make([]int64, 2000)
		for i := range nums {
			hi := nextRandom(&seed)
			nums[i] = hi*65536 + nextRandom(&seed)
		}
		arrays = append(arrays, nums)
		qs := make([][]int64, 100000)
		for k := range qs {
			a := nextRandom(&seed) % 2000
			b := nextRandom(&seed) % 2000
			if a < b {
				qs[k] = []int64{a, b}
			} else {
				qs[k] = []int64{b, a}
			}
		}
		asked = append(asked, qs)
	}
	var total, check int64
	for r := 0; r < 4; r++ {
		for _, x := range maximumSubarrayXor(arrays[r], asked[r]) {
			total += x
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("4 arrays of 2000 values, 100000 queries each: answer sum %d, checksum %d\n", total, check)
}
