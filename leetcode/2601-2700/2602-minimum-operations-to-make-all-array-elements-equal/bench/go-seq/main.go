// LeetCode #2602: Minimum Operations to Make All Array Elements Equal --
// the ★ arm in Go, benched: the same sort, prefix sums and binary search
// (sort.Search), and the same workload as equal.kara.
package main

import (
	"fmt"
	"sort"
)

func minOperations(nums []int64, queries []int64) []int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	n := len(sorted)
	prefix := make([]int64, n+1)
	for i := 0; i < n; i++ {
		prefix[i+1] = prefix[i] + sorted[i]
	}
	answers := make([]int64, 0, len(queries))
	for _, q := range queries {
		k := sort.Search(n, func(i int) bool { return sorted[i] >= q })
		below := int64(k)*q - prefix[k]
		above := (prefix[n] - prefix[k]) - int64(n-k)*q
		answers = append(answers, below+above)
	}
	return answers
}

var seed int64 = 2602

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func main() {
	nums := make([]int64, 100000)
	for i := range nums {
		nums[i] = wide()%1000000000 + 1
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for j := 0; j < 10; j++ {
			i := wide() % 100000
			nums[i] = wide()%1000000000 + 1
		}
		queries := make([]int64, 1000)
		for j := range queries {
			queries[j] = wide()%1000000000 + 1
		}
		for _, answer := range minOperations(nums, queries) {
			check = (check*31 + answer%1000000007 + pass) % 1000000007
		}
	}
	fmt.Printf("200 passes over 100000 numbers, 1000 queries each: checksum %d\n", check)
}
