// LeetCode #3532 bench -- Go: the
// star arm (component labels from one
// scan) on 100 instances of n = 50000
// with 50000 queries each. nums[i] =
// i + 4 * (i / 100) + start, so gaps
// are 1 inside each block of 100 nodes
// and 5 across a block boundary; with
// max_diff = 1 the components are
// exactly those blocks. start is drawn
// per instance from the LCG (seed
// 3532, taken mod 1000). Queries take
// u = (start + i * 99991) % 50000 (a
// coprime step, so u permutes the
// nodes) and v = u + offset with
// offset = (i * 37 + start) % 201 - 100,
// clamped to 0..49999, so about half
// the queries stay inside one block.
// Generation is inside the timed
// region. The checksum folds in each
// instance's true count.
package main

import "fmt"

func pathExistenceQueriesI(n int64, nums []int64, maxDiff int64, queries [][]int64) []bool {
	label := make([]int64, 0, n)
	var current int64
	for i := int64(0); i < n; i++ {
		if i > 0 && nums[i]-nums[i-1] > maxDiff {
			current++
		}
		label = append(label, current)
	}
	answer := make([]bool, 0, len(queries))
	for _, q := range queries {
		answer = append(answer, label[q[0]] == label[q[1]])
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func foldAnswer(check int64, answer int64) int64 {
	return (check*131 + answer + 1) % 1000000007
}

func main() {
	var seed int64 = 3532
	var check int64
	for instance := 0; instance < 100; instance++ {
		start := nextRandom(&seed) % 1000
		nums := make([]int64, 0, 50000)
		for i := int64(0); i < 50000; i++ {
			nums = append(nums, i+4*(i/100)+start)
		}
		queries := make([][]int64, 0, 50000)
		for i := int64(0); i < 50000; i++ {
			u := (start + i*99991) % 50000
			offset := (i*37+start)%201 - 100
			v := u + offset
			if v < 0 {
				v = 0
			}
			if v > 49999 {
				v = 49999
			}
			queries = append(queries, []int64{u, v})
		}
		answer := pathExistenceQueriesI(50000, nums, 1, queries)
		var trueCount int64
		for _, b := range answer {
			if b {
				trueCount++
			}
		}
		check = foldAnswer(check, trueCount)
	}
	fmt.Printf("100 instances: checksum %d\n", check)
}
