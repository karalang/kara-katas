// LeetCode #1906: Minimum Absolute Difference Queries --
// the bench in Go: the ★ arm over 20 calls, as min_difference.kara.
package main

import "fmt"

func minDifference(nums []int64, queries [][]int64) []int64 {
	n := len(nums)
	before := make([][101]int64, n+1)
	for i := 0; i < n; i++ {
		before[i+1] = before[i]
		before[i+1][nums[i]]++
	}
	answers := []int64{}
	for _, q := range queries {
		l, r := q[0], q[1]
		var best, last int64 = -1, 0
		for v := int64(1); v < 101; v++ {
			if before[r+1][v] > before[l][v] {
				if last > 0 && (best < 0 || v-last < best) {
					best = v - last
				}
				last = v
			}
		}
		answers = append(answers, best)
	}
	return answers
}

var seed int64 = 1906

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	nums := make([]int64, 100000)
	for i := range nums {
		nums[i] = 1 + nextRandom()%100
	}
	var sets [8][][]int64
	for s := range sets {
		sets[s] = make([][]int64, 20000)
		for k := range sets[s] {
			l := nextRandom() % 99000
			sets[s][k] = []int64{l, l + nextRandom()%1000}
		}
	}
	var check int64
	for i := int64(0); i < 20; i++ {
		for _, a := range minDifference(nums, sets[(check+i)%8]) {
			check = (check*31 + a + 1) % 1000000007
		}
	}
	fmt.Printf("20 calls: checksum %d\n", check)
}
